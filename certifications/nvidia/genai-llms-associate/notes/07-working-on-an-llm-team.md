# Working on an LLM Team: Papers, Keras, Scripts, Data and Charts

**Last reviewed:** 2026-12-26

Several NCA-GENL objectives describe the daily work of a junior team member: read a paper, train a small model, write a script, collect data, compare tools, and show a result. The code here was run on a CPU with Python 3, Keras 3.16.0 (PyTorch backend), scikit-learn 1.10.0 and Matplotlib 3.11.2.

## Reading a research paper

Do not read from the first page to the last. Read in three passes.

| Pass | Time | Read | Decide |
|---|---|---|---|
| 1 | 5 minutes | Title, abstract, figures, conclusion | Is it relevant to us? |
| 2 | 30 minutes | Introduction, method overview, main results table | What is new, and how big is the gain? |
| 3 | Hours | Method details, ablations, appendix, code | Can we use or repeat it? |

Then test the claims:

- **Compared with what?** A weak or old baseline makes any method look good.
- **Same budget?** A model with more parameters or data should win.
- **How many runs?** A gain of 0.3 points from one run may be chance.
- **Which part helped?** An **ablation** removes one part at a time to find out.
- **Was the test data clean?** Benchmark questions often leak into training data.
- **Can others repeat it?** Look for code, data and settings.
- **What does it cost?** Look for latency and memory, not only accuracy.

A **preprint**, such as most papers on arXiv, has not been through peer review. That does not make it wrong, but it puts more of the checking on you.

To follow trends, watch for ideas that several independent groups confirm. One paper is a claim. Practise on the summaries in this site's [paper index](../../../../INDEX.md): read the original first, write three sentences, then compare.

- **Ablation study** - an experiment that removes or changes one part of a method at a time to show how much each part contributes.
- **Baseline** - the existing method a new one is compared with; a weak baseline makes gains look larger than they are.
- **Preprint** - a paper shared publicly before peer review, common on arXiv.
- **Data contamination** - test questions that also appear in the training data, which makes benchmark scores too high.

## A small Keras model, and a fair comparison

**Keras** is a high-level library for building neural networks. Since version 3 it runs on TensorFlow, JAX or PyTorch.

```python
import os
os.environ["KERAS_BACKEND"] = "torch"          # set before importing keras
import keras
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

keras.utils.set_random_seed(0)
X, y = load_breast_cancer(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, random_state=0, stratify=y)

base = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
base.fit(X_tr, y_tr)

scale = StandardScaler().fit(X_tr)             # fit on training data only
model = keras.Sequential([
    keras.layers.Input((30,)),
    keras.layers.Dense(16, activation="relu"),
    keras.layers.Dropout(0.3),
    keras.layers.Dense(1, activation="sigmoid"),
])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
model.fit(scale.transform(X_tr), y_tr, validation_split=0.2, epochs=200, verbose=0,
          callbacks=[keras.callbacks.EarlyStopping(patience=10, restore_best_weights=True)])
```

Accuracy on the 114 test rows:

```
logistic regression    0.982
Keras network          0.947
```

The simple model did better. That is common on small tables of numbers, and it is why you train a baseline first. The gap is four rows, so another split could change it.

| Step | What it sets |
|---|---|
| `Sequential` and layers | The shape of the network |
| `compile` | Optimizer, loss and metrics |
| `fit` | Training, with validation data and callbacks |
| `evaluate` / `predict` | Test results and new predictions |

Match the last layer to the loss: one sigmoid unit with `binary_crossentropy`, N softmax units with `sparse_categorical_crossentropy` for integer labels, and one plain unit with `mse` for a number.

- **Keras** - a high-level neural network library that runs on TensorFlow, JAX or PyTorch.
- **Epoch** - one full pass over the training data.
- **EarlyStopping** - a Keras callback that ends training when the validation score stops improving.

## Writing a script others can trust

A good small script does one job, checks its input, and has a test. This one removes duplicate lines from a text file:

```python
"""Remove duplicate and very short lines from a text file."""
import argparse, sys

def clean(lines, min_words=3):
    seen, kept = set(), []
    for line in lines:
        text = " ".join(line.split())
        key = text.lower()
        if len(text.split()) >= min_words and key not in seen:
            seen.add(key)
            kept.append(text)
    return kept

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("path")
    p.add_argument("--min-words", type=int, default=3)
    a = p.parse_args()
    with open(a.path, encoding="utf-8") as f:
        lines = f.readlines()
    kept = clean(lines, a.min_words)
    print("\n".join(kept))
    print(f"read {len(lines)}, kept {len(kept)}", file=sys.stderr)

if __name__ == "__main__":
    main()
```

```python
from dedup import clean

def test_removes_duplicates_ignoring_case_and_spaces():
    assert clean(["The cat sat", "the  CAT sat "]) == ["The cat sat"]

def test_drops_short_lines():
    assert clean(["Too short", "This one is fine"]) == ["This one is fine"]
```

The logic sits in `clean`, away from files and printing, so it is easy to test. The count goes to the error stream, so it does not mix with the data.

When you work under a senior colleague:

1. Agree on the input, output and a "done" example before you start.
2. Make small changes, and ask for review early.
3. Keep keys out of the code. Read them from the environment.
4. Pin package versions and record random seeds.
5. Say what you did not test.

- **Unit test** - a small automatic check that one function returns the expected result for a given input.

## Collecting and preparing large datasets

**Before you scrape,** ask whether you may. Check the site's terms, copyright, and personal data rules, and prefer an official API or an existing licensed dataset. Respect `robots.txt`, the file where a site says what automated visitors may fetch:

```python
from urllib.robotparser import RobotFileParser
r = RobotFileParser()
r.parse("User-agent: *\nDisallow: /private/\nCrawl-delay: 5".splitlines())
r.can_fetch("study-bot", "https://example.com/articles/1")   # True
r.can_fetch("study-bot", "https://example.com/private/1")    # False
r.crawl_delay("study-bot")                                   # 5 seconds
```

`robots.txt` states a wish. It is not a licence to use the content.

A pretraining pipeline then works like this:

| Step | Purpose |
|---|---|
| 1. Extract text | Remove menus, scripts and adverts |
| 2. Identify language | Keep the languages you want |
| 3. Filter for quality | Drop spam, very short pages and repeated text |
| 4. Remove duplicates | Exact copies by hash, near copies by similarity (MinHash) |
| 5. Remove personal data | Names, addresses, account numbers |
| 6. Remove test data | Take out text that matches your benchmarks |
| 7. Tokenize and pack | Turn text into token IDs, and fill fixed-length blocks |
| 8. Record sources | Where each document came from, and under what terms |

Amounts differ by stage. Pretraining uses very large amounts of plain text. Fine-tuning uses hundreds to many thousands of prompt and answer pairs. Preference data for RLHF has pairs of answers, with the one people preferred. NVIDIA's NeMo Curator does steps 2 to 5 on GPUs.

- **robots.txt** - a file on a website that tells automated visitors which pages not to fetch and how fast to go.
- **MinHash** - a method that finds near-duplicate documents quickly by comparing short signatures instead of full text.

## Judging a new tool or technology

Score the options on the same list, and weigh what matters for your case:

| Factor | Questions |
|---|---|
| Cost | Price per request, hardware, staff time, cost to leave |
| Portability | Does it run on other clouds and GPUs? Are the formats open? |
| Compatibility | Does it work with our Python, CUDA, driver and model versions? |
| Usability | How long until a new person is productive? Are the docs and errors clear? |
| Maturity | Release history, open issues, who maintains it, licence |
| Security | Where does the data go? Who can see it? |

Set the must-haves first and drop anything that fails one. Then try the two best options for a day each on your own task. A demo shows the vendor's best case, and a trial shows yours.

- **Portability** - how easily software or a model moves to another platform, cloud or type of hardware.

## Making a chart that answers a question

```python
import matplotlib.pyplot as plt

batch = [1, 4, 8, 16, 32]
p95 = [0.6, 0.7, 0.9, 1.6, 3.4]                # example numbers

fig, ax = plt.subplots(figsize=(6, 3.5))
ax.plot(batch, p95, marker="o")
ax.axhline(2, linestyle="--", color="gray")
ax.text(1, 2.1, "2 s target", color="gray")
ax.set_title("Latency passes the target above batch size 16")
ax.set_xlabel("Batch size (requests)")
ax.set_ylabel("p95 latency (seconds)")
ax.set_ylim(0)
fig.savefig("latency.png", dpi=150, bbox_inches="tight")
```

What makes it useful:

- The title states the finding, not only the topic.
- Both axes have names and units.
- The target line lets the reader judge the result.
- The axis starts at zero, so differences are not exaggerated. Bars must always start at zero.
- Colour is not the only signal, because some readers cannot tell colours apart.

Use Matplotlib or Seaborn for reports, and Plotly or a dashboard tool when people need to explore. Always say how many data points are behind a chart.

- **p95 latency** - the time within which 95% of requests finish; it shows slow cases that an average hides.

## Check yourself against the objectives

You should be able to give five questions to ask of a paper's results; build, train and evaluate a small Keras model and compare it with a baseline; write a script with a test; list the steps from web pages to training tokens and the checks before scraping; compare two tools on cost, portability, compatibility and usability; and make a chart whose title states the finding.
