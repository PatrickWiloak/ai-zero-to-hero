# The Data Science Workflow: CRISP-DM, Time Series, Synthetic Data, Memory, Benchmarks and Scaling

**Last reviewed:** 2026-12-26

The first four notes cover the RAPIDS libraries. The exam also asks about the work around them, and this page fills those gaps. Outputs are real but were run on a CPU (pandas 2.3.3, scikit-learn 1.10.0, Dask 2026.11.0, 4 cores), because no GPU was available. The methods carry over to cuDF and cuML; the timings do not. GPU code is marked not run.

## CRISP-DM

CRISP-DM (Cross-Industry Standard Process for Data Mining) splits a project into six phases. It is a loop, not a straight line.

| Phase | Question it answers | Output | Where acceleration helps |
|---|---|---|---|
| 1. Business understanding | What decision will this change, and how is success measured? | A goal, a metric, a baseline | Not at all |
| 2. Data understanding | What data exists, and can it be trusted? | Exploration, a data quality report | cuDF for profiling large tables |
| 3. Data preparation | What table does the model need? | A clean feature table | cuDF, Dask-cuDF, Spark on GPUs |
| 4. Modeling | Which model works best? | Trained candidates | cuML, XGBoost on a GPU |
| 5. Evaluation | Does it meet the business goal from phase 1? | A go or no-go decision | Little |
| 6. Deployment | How is it used, watched and retrained? | A running service or report | GPU inference, if latency requires it |

Two arrows are often tested. Modeling sends you back to preparation when a model needs different features. Evaluation sends you back to business understanding when a good model does not solve the problem. A high score on the test set is phase 4 work. Asking whether it is worth deploying is phase 5.

- **CRISP-DM** - a six-phase process for data projects: business understanding, data understanding, data preparation, modeling, evaluation and deployment, with loops between them.

## Finding and acquiring data

Before downloading a dataset, check five things:

1. **Fit.** Does it cover the population, period and labels you need?
2. **Rights.** Does the license allow your use, including commercial use and training a model?
3. **Privacy.** Does it contain personal data, and do you have a lawful reason to hold it?
4. **Quality.** How was it collected, who is missing, and how were labels made?
5. **Size and format.** Will it fit in GPU memory, and is it columnar? Parquet lets you read only the columns you need.

Start with your own organization's data, since it matches your problem best. Then try public sources such as government portals, the UCI Machine Learning Repository, Kaggle and Hugging Face, then paid providers. Record the source, version, date and license, so the result can be reproduced.

## Anomalies in a time series

An anomaly is a value that is unusual for its moment, not simply a large value. I made 8 weeks of hourly data with daily and weekly cycles and hid 5 anomalies in it:

```
method                              flagged   caught   false alarms
global z-score above 3                 0       0 / 5        0
rolling 24-hour z-score above 3        0       0 / 5        0
isolation forest on the raw value      7       1 / 5        6
seasonal residual, robust z above 4    7       5 / 5        2
isolation forest on the residual       6       5 / 5        1
```

The first two find nothing, because the daily cycle is larger than the anomalies. Once the expected pattern is removed, even a simple threshold works. Removing the season mattered more than the choice of model.

```python
prev = pd.concat([s.shift(168 * k) for k in (1, 2, 3, 4)], axis=1).median(axis=1)  # same hour, past 4 weeks
resid = s - prev
mad = (resid - resid.median()).abs().median() * 1.4826       # a spread that outliers do not inflate
flag = (resid - resid.median()).abs() / mad > 4
```

Three habits help:

- Use only past values for the baseline. An average that includes the future will look better than it can be in production.
- Use the median and MAD. A mean and standard deviation are pulled toward the outliers you are looking for.
- Set the threshold by the cost of a false alarm against a miss.

cuDF provides the same `shift` and `rolling` operations, so the residual can be computed on the GPU when there are many series.

- **Time-series anomaly** - a value that is unusual for its time, judged against the expected seasonal pattern and not the overall average.
- **Seasonal residual** - what is left after subtracting the expected value for that hour, day or season; anomalies stand out in it.
- **MAD** - median absolute deviation, a measure of spread that outliers barely affect, used in place of the standard deviation.

## Plotting a time series

Draw these three before modeling:

| Plot | Shows | How |
|---|---|---|
| Line with a rolling mean | Trend, level shifts, gaps | `s.plot()`, `s.rolling(24).mean().plot()` |
| Average by hour or weekday | The shape of the season | `s.groupby(s.index.hour).mean().plot()` |
| Autocorrelation | Which lags repeat | `pandas.plotting.autocorrelation_plot(s)` |

In the series above, the correlation with 12 hours earlier was -0.64, with 24 hours earlier 0.93, and with one week earlier 0.98. That tells you the season is daily and weekly before you fit anything.

A screen is only a few thousand pixels wide, so do not send 100 million points to a plotting library. Aggregate on the GPU first (`resample` or `groupby`), then move the small result to the CPU and plot it with Matplotlib or Plotly.

## Synthetic data

Synthetic data helps when real rows are scarce, private or missing a case you must test. Three kinds are easy to confuse:

| Kind | Example | Good for |
|---|---|---|
| Random data with a schema | `cudf.datasets.timeseries()`, `cudf.datasets.randomdata()` | Testing a pipeline |
| Data from a known pattern | `cuml.datasets.make_classification`, `make_regression`, `make_blobs` | Benchmarks, checking an algorithm |
| Data modeled on real rows | Interpolating between minority rows (SMOTE), sampling from a fitted distribution | Augmenting a training set |

```python
import cudf                                  # not run: needs a GPU
from cuml.datasets import make_classification

events = cudf.datasets.timeseries(start="2026-01-01", end="2026-01-31", freq="1s", seed=0)
X, y = make_classification(n_samples=1_000_000, n_features=20, random_state=0)
```

**Augmentation has a cost.** I trained on data where 5% of rows were positive, then added interpolated positive rows until the classes were equal. Both models were tested on real rows only:

```
training data                recall   precision   average precision
real only                    0.23     0.94        0.47
plus interpolated positives  0.68     0.15        0.35
```

Recall rose, but precision collapsed, and average precision says the ranking got worse. The extra rows mostly moved the decision threshold, which you can do without inventing data. Always compare with simply changing the threshold or class weights.

**Keep the relationships.** Sampling each column separately gives believable columns and an unbelievable table. In my data the strongest correlation was -0.73. Sampled column by column it became 0.0; sampled from a joint distribution it was -0.72.

Two rules: create synthetic rows from the training split only, or they leak into the test set, and do not assume they are anonymous, since a generator can reproduce real records.

- **Synthetic data** - generated rows used to test pipelines, benchmark algorithms or add to scarce training data; always evaluate on real data.
- **SMOTE** - a method that creates new minority-class rows by interpolating between a real one and its nearest neighbors.

## How much memory a dataset needs

Check the size in memory, not the size on disk. One million rows with five columns:

```
CSV on disk                         38.7 MB
Parquet on disk                     13.8 MB
pandas, default types              130.5 MB
pandas, chosen types                11.0 MB
```

The Parquet file would have led you to guess about a tenth of the real figure. `df.memory_usage(deep=True)` gives the true number. Without `deep=True`, pandas reported 40.0 MB, because it counted only the pointers to the strings.

| Column | Default | Better | MB before | MB after |
|---|---|---|---:|---:|
| Row ID up to 1 million | int64 | int32 | 8.0 | 4.0 |
| Quantity 0 to 99 | int64 | int8 | 8.0 | 1.0 |
| Price | float64 | float32 | 8.0 | 4.0 |
| State, 4 values | string | category | 56.5 | 1.0 |
| Flag, Y or N | string | bool | 50.0 | 1.0 |

cuDF stores strings more compactly than pandas object columns, so expect a smaller saving there. Measure with the same call on the cuDF DataFrame.

Smaller types have limits. Adding two `int8` values of 100 gave -56, with no error. `float32` holds about 7 digits, and turned 16,777,217 into 16,777,216, so keep IDs and money totals out of it.

**Will it fit?** Compare the need with what is free:

1. Estimate the table: rows times bytes per row, summed over columns. You can load 1% and multiply.
2. Leave room for work. Joins, sorts and group-bys build temporary copies, so a table that just fits will still fail. Planning for two to three times the table size is a common rule of thumb, not a guarantee.
3. Read what is free with `nvidia-smi --query-gpu=memory.total,memory.free --format=csv`. Total is not free: other processes and the RMM pool take a share.
4. If it does not fit, in this order: drop columns, choose smaller types, read in chunks, allow spilling to host memory, then use several GPUs.

- **memory_usage(deep=True)** - the DataFrame call that reports true memory use, including the contents of string columns.
- **Working memory** - the extra memory that joins, sorts and group-bys need for temporary copies, on top of the table itself.

## Designing a benchmark

A fair benchmark changes one thing. To compare two libraries, keep the data, the task, the machine and the output the same.

1. **State the question.** "Is library B faster for our group-by on 3 million rows?" is testable. "Which is faster?" is not.
2. **Check that both give the same answer** before timing anything.
3. **Time the whole task.** On a GPU, include reading the file and moving data to and from the device. Leaving out the transfer is the most common way to flatter a GPU.
4. **Separate the first run.** It includes compiling, caching and memory setup. Report it, then repeat several times and use the median with the range.
5. **Wait for the GPU to finish.** Some GPU libraries return before the work is done, so synchronize before stopping the clock.
6. **Test several sizes.** The winner often changes with scale.
7. **Record** versions, hardware, data types and settings.

A small CPU example, reading a file and taking a grouped mean of 3 million rows:

```
same answer: True
library    first run   median of next 7
pandas     78 ms       70 ms
pyarrow    24 ms       24 ms
```

**Know the ceiling.** Speeding up part of a job limits the total gain (Amdahl's law). If a step becomes 20 times faster:

```
share of the job that is accelerated   50%    80%    95%
total speedup                          1.9x   4.2x   10.3x
```

So profile first, and speed up the step that takes the most time.

- **Amdahl's law** - the total speedup is limited by the part you did not accelerate; making 80% of a job 20 times faster gives only 4.2 times overall.
- **Warm-up run** - the first run of a benchmark, which includes compilation and setup and should be reported apart from the rest.

## Balancing accuracy and inference speed

Try several models quickly and record accuracy and speed together. On 40,000 rows:

```
model                    accuracy   fit       rows per second   one row
logistic regression      0.658       0.23 s        26,200,000    0.12 ms
forest, 10 trees         0.871       1.34 s           620,000    0.73 ms
forest, 50 trees         0.910       6.69 s           131,000    2.84 ms
forest, 200 trees        0.922      26.45 s            33,000   10.67 ms
gradient boosting        0.904       0.43 s           761,000    0.96 ms
```

The 10-tree forest can be ruled out: gradient boosting is both more accurate and faster at bulk prediction. The other four are on the **Pareto frontier**, where you can only gain accuracy by giving up speed. The choice among them is a business one. Going from gradient boosting to 200 trees buys 1.8 points of accuracy for about 11 times the wait per row.

To move quickly: tune on a sample, stop weak trials early, set the latency limit before you start, and measure at the batch size you will really use. Throughput and one-row latency are different numbers, and GPUs improve the first far more than the second.

- **Pareto frontier** - the set of models where none is beaten on both accuracy and speed; choose among these by what the application needs.
- **Throughput and latency** - rows predicted per second against the time for one request; larger batches raise throughput and also raise latency.

## Caching to avoid a shuffle

A **shuffle** moves rows between partitions so that all rows with the same key end up together. Joins, shuffled group-bys and sorts need one, and it is often the slowest step because data crosses the network. If several steps need the same grouping, shuffle once and keep the result.

I ran three per-key calculations on 8 million rows in 16 partitions, with Dask 2026.11.0 on 4 CPU workers:

```
shuffle for every calculation    4.8 s
shuffle once, then persist()     1.7 s
```

```python
by_key = ddf.shuffle("k").persist()   # stays in worker memory
wait(by_key)
```

`persist()` keeps the result on the workers. `compute()` brings it back to one process, which can run out of memory. The same code works with Dask-cuDF, where the persisted data sits in GPU memory, so only cache what you will reuse and release it afterwards. Two other ways to shuffle less: select columns and filter rows first, and broadcast a small table to every worker instead of shuffling a large one to meet it.

- **Shuffle** - moving rows between partitions so equal keys end up together; usually the most expensive step in a distributed job.
- **persist()** - the Dask call that computes a collection and keeps it in worker memory for reuse, unlike `compute()`, which returns it to the client.

## Choosing a split

| Data | Split | Why |
|---|---|---|
| Plenty of independent rows | Random train, validation and test | Simple, and each set looks alike |
| A rare class | Stratified | Keeps the class share the same in each set |
| Little data | k-fold cross-validation | Every row is used for testing once |
| A time order | By date, older rows for training | A random split lets the model see the future |
| Several rows per person, device or store | By group | Otherwise the model can recognize the person |

The last row causes the most misleading results. I made 300 patients with 10 rows each, and gave every patient a random label, so there was nothing real to learn:

```
split by row        accuracy 0.997
split by patient    accuracy 0.551
```

The first number is the model remembering patients. The second is close to the truth, a coin toss.

- **Group split** - a split that keeps all rows of one person, device or store on the same side, so the test measures unseen groups.

## One GPU or several

| | One GPU | Several GPUs |
|---|---|---|
| Choose it when | The data and working memory fit | They do not fit, or one run takes too long |
| cuML | Import from `cuml` | Import from `cuml.dask`, with a Dask cluster of one worker per GPU |
| Data | cuDF | Dask-cuDF, partitioned across GPUs |
| Extra cost | None | Shuffles, communication, uneven partitions |

`cuml.dask` covers a subset of the library, including linear and logistic regression, k-means, DBSCAN and random forests. Compare the two fairly: same data, same settings, same accuracy. Then divide the speedup by the number of GPUs. A run that is 3 times faster on 4 GPUs has 75% scaling efficiency. If many small models are needed, training one per GPU often beats spreading each model over all of them.

The same reasoning applies to **scaling inference**. Split the rows, load the model once per worker, predict in batches, and write each partition out separately. No worker needs to talk to another, so this scales well across GPUs and nodes.

There is also a route with no code change. `python -m cuml.accel script.py` runs an existing scikit-learn script on the GPU where it can, and falls back to the CPU where it cannot (not run here). Check its log before you credit a result to the GPU.

- **cuml.accel** - NVIDIA's zero-code-change mode that runs scikit-learn code on a GPU and falls back to the CPU for unsupported operations.
- **Scaling efficiency** - speedup divided by the number of GPUs; 3 times faster on 4 GPUs is 75%.

## DLProf and what replaced it

The exam names **DLProf**, NVIDIA's Deep Learning Profiler. Its [user guide](https://docs.nvidia.com/deeplearning/frameworks/dlprof-user-guide/index.html) says version 1.8.0 is the final release, so learn what it was for rather than its commands. It linked GPU time back to layers of the model, reported which operations could use Tensor Cores but did not, and suggested fixes.

For current work use [Nsight Systems](https://docs.nvidia.com/nsight-systems/UserGuide/index.html), which shows the whole timeline, and the profiler in your framework. Look for the same things: gaps where the GPU waits for data, operations left in full precision, and time spent copying between CPU and GPU.

- **DLProf** - NVIDIA's Deep Learning Profiler, which ties GPU time to model operations and flags missed Tensor Core use; version 1.8.0 was its final release.

## Check yourself against the objectives

Name the six CRISP-DM phases and the two common loops; list five checks before using a dataset; explain why a global z-score misses seasonal anomalies; pick three plots for a new series; say why synthetic columns must be sampled together; estimate a table's memory from its types and say how much room to leave; list the steps of a fair benchmark; use Amdahl's law to judge a proposed speedup; say why persisting after a shuffle helps; pick a split for repeated rows per person; and work out scaling efficiency from two timings.
