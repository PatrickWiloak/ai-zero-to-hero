# Queue

Content work the **queue loop** builds for this site (nobler-os `scripts/loops/queue-loop.mjs`, loop `queue-z2h-ai`, docs/LOOPS.md "queue"). Items are written by the **content-gaps loop** (`content-gaps-z2h-ai`, since 2026-11-13) from the gap docs, TODO.md content lines, Search Console and the vendors' cert pages, already `approved` (Patrick, 2026-11-13: "auto-build, I land"). Patrick may add, edit or delete items by hand too. The loop reads this file at `origin/main` only.

**A push to this repo publishes the site**, so nothing here lands on its own: each built item waits on a local branch for Patrick.

## Format

Each item is a `## Q-NNN: title` section with these fields, then `### Spec` and `### Done when`:

- `status`: `proposed` | `approved` (the loop may build it) | `in-progress` | `done` | `failed`. The loop builds `approved` items, oldest `added` first. It writes `done` + a `result` line on its branch; `failed` (with the reason) lives in its state file (`~/.cache/loops/queue/state-ai-zero-to-hero.json`). To retry, change the spec or run `node ~/coding/nobler-os/scripts/loops/queue-loop.mjs --repo ai-zero-to-hero --retry Q-NNN`.
- `added`: YYYY-MM-DD. `source`: where the item came from (gap doc, TODO line, search data, vendor page). `after` (optional): items that must be landed first.
- `allow`: the backticked paths the change may touch (`*` within a folder, `**` any depth), including generated files its generators rewrite. Anything else changed fails the item. Never QUEUE.md or gate configuration.
- `### Done when`: one backticked command per line, run by the loop in the worktree; every one must exit 0. Allowed commands start with `python3 scripts/check_links.py`, `python3 scripts/check_counts.py`, `python3 scripts/build_flashcards.py --check`, `python3 scripts/check_freshness.py`, `grep`, `test -f`, `test ! -f` - no `;`, `&`, `|`, `<`, `>`, `$`, backticks or backslashes. The repo's full local gate (`scripts/check-ci-local.mjs`) always runs after them, and an independent reviewer must approve the diff.

The builder may read vendor docs sites (WebFetch, vendor domains only) to check exam codes and facts.

## Landing a built item

The loop commits to a local `loop/queue-<id>` branch and never pushes; the branch expires after 14 days. Read it, then land it:

```bash
git -C ~/coding/ai-zero-to-hero log -p main..loop/queue-q-001
git -C ~/coding/ai-zero-to-hero merge --ff-only loop/queue-q-001
ship ai-zero-to-hero --no-deploy        # the push deploys the site
```

## Q-001: PMLE flashcards for Model Garden, Model Armor and Model Monitoring

- status: done
- added: 2026-11-16
- result: 2026-11-21 already built by card-fix in 40bdf76 (17 cards); all done-when checks pass, so the queue retry was redundant
- source: TODO.md line "Add PMLE flashcards for monitoring, Model Garden and Model Armor"
- allow: `certifications/gcp/machine-learning-engineer/flashcards.csv`

### Spec

Append cards to the hand-written deck `certifications/gcp/machine-learning-engineer/flashcards.csv` (header `Question,Answer,Tags`; keep the existing 26 cards untouched; the deck is not in `certifications/flashcards-generated.txt`, so do not touch that list). Today the deck has no card on Model Garden, Model Armor or Model Monitoring, although the notes cover all three. Add 12 to 16 cards, each answer taken from the notes, tagged `notes,ml-foundation-models-and-tuning` or `notes,ml-monitoring-ai-solutions` like the existing rows:

- Model Garden (`notes/ml-foundation-models-and-tuning.md`, "Model Garden" section): the three content groups (foundation, fine-tunable, task-specific); the three open-model serving routes (MaaS serverless API, self-deployment on your own endpoint/VPC, prebuilt containers such as vLLM, Hex-LLM, TGI) and when to pick each; the order of selection constraints.
- Model Armor (`notes/ml-monitoring-ai-solutions.md`, "Model Armor" part): what it screens for (prompt injection, jailbreaks, sensitive data, malicious URLs, responsible-AI categories); templates, with separate ones for prompts and responses; the `SanitizeUserPrompt` and `SanitizeModelResponse` methods; inspect only versus inspect and block as the rollout path; why regex and built-in Gemini safety filters are the wrong answer to prompt injection.
- Model Monitoring (same file, "6.2 Monitoring predictive models"): skew versus drift versus concept drift versus attribution drift and which need labels; v1 (GA, per endpoint, default alert threshold 0.3) versus v2 (Preview, per model version); L-infinity for categorical and Jensen-Shannon for numerical features.

Use the notes' wording and facts only; do not add facts the notes lack. Quote fields containing commas. Run `python3 scripts/build_flashcards.py --check` and the link checker.

### Done when

- `grep -qF 'Model Armor' certifications/gcp/machine-learning-engineer/flashcards.csv`
- `grep -qF 'SanitizeUserPrompt' certifications/gcp/machine-learning-engineer/flashcards.csv`
- `grep -qF 'Model Garden' certifications/gcp/machine-learning-engineer/flashcards.csv`
- `grep -qF 'Jensen-Shannon' certifications/gcp/machine-learning-engineer/flashcards.csv`
- `python3 scripts/build_flashcards.py --check`
- `python3 scripts/check_links.py`

## Q-002: Flashcard deck for the Databricks ML Professional guide

- status: approved
- added: 2026-11-22
- source: TODO.md line "2026-11-22 Flashcards still missing (hub shows "-"): add `- **Term** - definition` Key terms to Databricks ML Professional notes"
- allow: `certifications/databricks/ml-professional/notes/02-mlops-pipeline.md`, `certifications/databricks/ml-professional/notes/05-monitoring.md`, `certifications/databricks/ml-professional/flashcards.csv`, `certifications/flashcards-generated.txt`

### Spec

`certifications/databricks/ml-professional/` has no `flashcards.csv` (`git ls-files` shows only README, fact-sheet, notes/01-05, practice-plan, scenarios, strategy), and its notes contain no `- **Term** - definition` lines, which `scripts/build_flashcards.py` extracts into cards (15 cards minimum, fact-sheet logistics count). The ML Associate and GenAI Associate guides already have decks; this one does not. Checked: no other page of the guide covers this as cards.

Add a `### Key terms` subsection of `- **Term** - definition` lines (definition at least 15 characters, one line, no code fences) built only from facts the notes already state, 8 or more terms per file (16 or more in total):

- `notes/05-monitoring.md`, after the "Key Concepts" list of the drift section:
> certifications/databricks/ml-professional/notes/05-monitoring.md:12: ### 1. Types of Drift
> certifications/databricks/ml-professional/notes/05-monitoring.md:21: **Key Concepts:**
  Terms: data drift, concept drift, prediction drift, label drift, KS test, Chi-squared test, PSI with its three bands (< 0.1, 0.1 - 0.25, > 0.25), Jensen-Shannon divergence (from the tables at lines 14-19, 29-41).
- `notes/02-mlops-pipeline.md`, after the "Key Concepts" list of the registry section:
> certifications/databricks/ml-professional/notes/02-mlops-pipeline.md:62: - Model aliases replace stage transitions (champion, challenger, etc.)
> certifications/databricks/ml-professional/notes/02-mlops-pipeline.md:116: ### 6. Automated Retraining
  Terms: model alias, model signature, model lineage, webhook, validation gate, champion/challenger, and the four retraining triggers (scheduled, drift-based, performance-based, event-based) from lines 62-67, 90-95, 99-103, 118-124.

Do not add facts the notes lack. Then run `python3 scripts/build_flashcards.py` (write mode creates `flashcards.csv` and adds `databricks/ml-professional` to `certifications/flashcards-generated.txt`; it rewrites nothing else), then `python3 scripts/build_flashcards.py --check` and the link checker. If the hub counts need regenerating, only the allowed files may change.

### Done when

- `grep -qF '### Key terms' certifications/databricks/ml-professional/notes/05-monitoring.md`
- `grep -qF '### Key terms' certifications/databricks/ml-professional/notes/02-mlops-pipeline.md`
- `test -f certifications/databricks/ml-professional/flashcards.csv`
- `grep -qF 'databricks/ml-professional' certifications/flashcards-generated.txt`
- `python3 scripts/build_flashcards.py --check`
- `python3 scripts/check_links.py`

## Q-003: Worked FLOPs-to-GPU-hours example in "The Cost of Training"

- status: approved
- added: 2026-11-23
- source: Search Console, last 28 days: /explainers/compute/cost-of-training: 146 impressions, position 7.6, 0 clicks
- allow: `explainers/compute/cost-of-training.md`

### Spec

The page gives the formula `GPU-hours = C / (peak FLOPS per GPU x utilisation x 3600)` but never runs it with numbers: the only worked checks are GPT-3's 6ND (FLOPs only) and DeepSeek-V3's dollar total. A reader cannot see what "utilisation" means in practice or how to turn FLOPs into GPU-hours. Searched the repo (`MFU`, `FLOPs utilization`, `GPU-hours`): papers/language-models/94-palm/summary.md:113 states PaLM's 46.2% MFU, papers/techniques/76-zero-megatron/summary.md:177 gives a ~30% MFU rule of thumb, and papers/language-models/15-llama/summary.md:140 lists LLaMA-65B at ~1M A100 GPU-hours; none of them walks the formula, and the cost page itself only mentions MFU in a definition sentence (line 51). Adds only the worked example below.

Lines the change builds on:
> explainers/compute/cost-of-training.md:44: ### From FLOPs to dollars
> explainers/compute/cost-of-training.md:47: GPU-hours  =  C  /  (peak FLOPS per GPU  x  utilisation  x  3600)
> explainers/compute/cost-of-training.md:55: ### How big should N and D be?

Insert, after the paragraph on price per GPU-hour and before line 55, a new heading `#### A worked check: LLaMA-65B GPU-hours` with a code block and 2-3 sentences:

- C = 6 x 65e9 x 1.4e12 = about 5.5e23 FLOPs (65B parameters, 1.4T tokens, per the LLaMA summary linked as `../../papers/language-models/15-llama/summary.md`).
- Reported compute: about 1M A100 GPU-hours (same summary, line 140), so 5.5e23 / (1e6 x 3600) is about 1.5e14 FLOP/s per GPU, roughly 150 TFLOPS.
- NVIDIA lists A100 peak BF16/FP16 Tensor Core at 312 TFLOPS dense (https://www.nvidia.com/en-us/data-center/a100/, fetched 2026-11-23; 624 with sparsity), so implied utilisation is about 49%. State that this is an outside-in estimate from rounded figures.
- Then price it: at an assumed rental rate (label it "assumed, for illustration", for example $2 per GPU-hour as DeepSeek used) the same run is about $2M, and halving utilisation would double the GPU-hours and the bill. Link the PaLM summary (46.2% MFU) as a published comparison point.

Add the NVIDIA A100 URL to the page's `## Sources` list. Do not change other text. Run the link checker.

### Done when

- `grep -qF 'A worked check: LLaMA-65B GPU-hours' explainers/compute/cost-of-training.md`
- `grep -qF 'nvidia.com/en-us/data-center/a100' explainers/compute/cost-of-training.md`
- `grep -qF '312 TFLOPS' explainers/compute/cost-of-training.md`
- `grep -qF '15-llama/summary.md' explainers/compute/cost-of-training.md`
- `python3 scripts/check_links.py`

## Q-004: Worked "is this gap real?" sampling-error example in Knowledge and Reasoning Benchmarks

- status: approved
- added: 2026-11-24
- source: Search Console, last 28 days: /explainers/benchmarks/knowledge-and-reasoning: 97 impressions, position 6.8, 0 clicks
- allow: `explainers/benchmarks/knowledge-and-reasoning.md`

### Spec

The page tells readers to ask "Is the difference bigger than the noise?" but only says "With a 198-question test, two points is four questions. Look for confidence intervals; if there are none, assume a few points are within noise." It never shows how big the noise is, so a reader cannot judge a launch-table gap. Searched the repo (`confidence interval`, `standard error`, `margin of error`, `binomial`, `noise`, `statistical`): explainers/benchmarks/contamination-and-saturation.md:91 says small test sets hide differences ("a gap of a few points is a handful of questions") with no calculation; explainers/benchmarks/human-preference-arenas.md:51 covers arena confidence intervals (Bradley-Terry), not accuracy on fixed question sets; learn/concepts/evals-for-llms.md:91 only mentions judge-vs-human noise; build/projects/set-up-eval-harness.md has no match for noise or significance. None computes an interval for a benchmark score. This item adds only that arithmetic (no vendor facts; every input is a figure already on the page).

Covered elsewhere: explainers/benchmarks/contamination-and-saturation.md (small test sets, a few points is a handful of questions, no calculation), explainers/benchmarks/human-preference-arenas.md (arena confidence intervals), learn/concepts/evals-for-llms.md (judge noise only), certifications/nvidia/genai-llms-professional/notes/evaluation-and-benchmarking.md (one line: report confidence intervals)

Lines the change builds on:
> explainers/benchmarks/knowledge-and-reasoning.md:113: 6. **Is the difference bigger than the noise?** With a 198-question test, two points is four questions. Look for confidence intervals; if there are none, assume a few points are within noise.
> explainers/benchmarks/knowledge-and-reasoning.md:116: For the practical side of running your own evals, see the hands-on `[Evals for LLMs](../../learn/concepts/evals-for-llms.md)`.

Insert after line 114's list item 7 and before line 116 a new heading `### Worked check: how big is the noise?` with a short code block and 3-4 sentences:

- Rule of thumb: the 95 percent margin of error on an accuracy p measured on n questions is about 1.96 x sqrt(p x (1 - p) / n).
- GPQA Diamond, n = 198, a model at 85 percent: sqrt(0.85 x 0.15 / 198) = 0.0254, so about plus or minus 5.0 points. A rival at 88 percent is inside that band, so the launch-table row cannot rank them.
- Text-only HLE, n = 2,158 (the Artificial Analysis subset on this page), a model at 60 percent: sqrt(0.6 x 0.4 / 2158) = 0.0105, so about plus or minus 2.1 points. A larger set shrinks the band by the square root of n, so quadrupling the questions only halves it.
- Caveat in one sentence: when two models answer the same questions, a paired comparison is tighter than two independent bands, so overlapping bands mean "unproven", not "equal"; and the interval covers question sampling only, not label errors or settings differences (steps 2 and 4 above).

Do not change other text. Run the link checker.

### Done when

- `grep -qF 'Worked check: how big is the noise?' explainers/benchmarks/knowledge-and-reasoning.md`
- `grep -qF '1.96' explainers/benchmarks/knowledge-and-reasoning.md`
- `grep -qF '5.0 points' explainers/benchmarks/knowledge-and-reasoning.md`
- `grep -qF '2.1 points' explainers/benchmarks/knowledge-and-reasoning.md`
- `python3 scripts/check_links.py`

## Q-005: Diagnosing an eval regression in the eval-harness project

- status: done
- added: 2026-12-02
- source: docs/content-gaps-2026-11-25.md, Wave 5 "Diagnosing an eval regression (deepen `build/projects/set-up-eval-harness.md` Step 5, which only detects one)"
- allow: `build/projects/set-up-eval-harness.md`
- result: 2026-12-05 loop/queue-q-005 (not pushed) - done-when + gate passed, reviewer approved: Adds the specified regression-triage section and flip-rate check, consistent with the harness code, links resolve, no ou

### Spec

Step 5 of the project builds `diff.py`, which flags any case that passed in the baseline and fails in the candidate, and Step 6 says "The PR fails if any case regresses." Nothing tells the reader what to do when a case flips: whether it is a real regression or noise, or whether the judge or the model changed. Grepped the page for `nondetermin`, `flaky`, `variance`, `run-to-run`, `seed`, `rerun`: no match. Grepped `learn/concepts/evals-for-llms.md` for the same words: no match (it says only "The whole point is regression detection" and "Score must not regress more than X% on each metric").

Covered elsewhere: learn/concepts/evals-for-llms.md (why to run evals before every prompt change, regression thresholds as a CI rule, no triage of a flip), explainers/concepts/sampling-and-decoding.md (line 56: temperature 0 does not guarantee identical outputs from a hosted API; the explainer, not a how-to), certifications/anthropic/claude-prompt-engineering-specialist/notes/06-prompt-evaluation-and-iteration.md (line 117: one bullet, judge inconsistent run-to-run, set temperature low), tools/comparisons/llm-observability.md (tool comparison, no triage steps), safety/security/ai-incident-response.md (incident lifecycle, not eval flips)

Lines the change builds on:
> build/projects/set-up-eval-harness.md:223: ## Step 5: Compare runs (regression detection)
> build/projects/set-up-eval-harness.md:251: sys.exit(1 if regressions else 0)
> build/projects/set-up-eval-harness.md:254: ## Step 6: CI integration

Insert after the Step 5 code block (after line 252) and before line 254 a new heading `### Diagnosing a regression: real, noise, or changed instrument?` with no new vendor facts (the page's own harness only), covering:

- A short table of three causes with the check for each: (1) run-to-run noise, since sampled model output and an LLM judge can both vary: run the baseline twice, count cases whose result flips with no change, and treat a case as a regression only if it fails in a majority of repeated runs (for example 3 runs); (2) a changed judge: the judge call uses `JUDGE_MODEL` and a rubric, so re-score the saved baseline answers with the new judge before blaming the candidate prompt; (3) a changed model version: record the model id in each `results/run-*.json` and compare ids before diffing.
- A small code block, an optional `--repeat N` loop or a `flaky.py` snippet that reads two baseline result files and prints the ids whose `passed` differs, so the reader can measure their own flip rate.
- One sentence linking `../../explainers/concepts/sampling-and-decoding.md` for why temperature 0 is not fully deterministic on a hosted API, and one linking `../../learn/concepts/evals-for-llms.md`.
- One decision rule: a candidate with N more failures than the noise floor measured by the two baseline runs is a regression; otherwise raise the sample or add cases.

Add a line to Verification: "Two runs of the unchanged prompt show your flip rate". Do not change other text. Run the link checker.

### Done when

- `grep -qF 'Diagnosing a regression: real, noise, or changed instrument?' build/projects/set-up-eval-harness.md`
- `grep -qF 'flaky.py' build/projects/set-up-eval-harness.md`
- `grep -qF 'sampling-and-decoding.md' build/projects/set-up-eval-harness.md`
- `grep -qF 'flip rate' build/projects/set-up-eval-harness.md`
- `python3 scripts/check_links.py`

## Q-006: Re-map the NCA-AIIO guide to NVIDIA's three-area exam blueprint

- status: done
- added: 2026-12-03
- source: docs/content-gaps-2026-11-25.md, Wave 1 table row "NCA-AIIO" (guide teaches 5 domains; vendor page shows 3 areas)
- allow: `certifications/nvidia/ai-infrastructure-operations-associate/README.md`, `certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md`, `certifications/nvidia/ai-infrastructure-operations-associate/practice-plan.md`, `certifications/nvidia/ai-infrastructure-operations-associate/strategy.md`, `certifications/nvidia/ai-infrastructure-operations-associate/flashcards.csv`, `certifications/practice-questions/nvidia-ai-infrastructure-operations-associate.md`, `careers/certifications/ai-certifications-guide.md`
- result: 2026-12-26 claude/confident-fermat-h9l6sc (PR #2) - built with the other six wrong-outline guides after re-reading the vendor page the same day, so the pages say "read 2026-12-26" and that done-when line was updated to match

### Spec

Source of truth: https://www.nvidia.com/en-us/learn/certification/ai-infrastructure-operations-associate/ (fetched 2026-12-03). It shows: code NCA-AIIO, one hour, 50 questions, $125, valid two years, online and remotely proctored, English, prerequisite "A basic understanding of data center infrastructure", and three weighted areas: AI Infrastructure 40%, Essential AI Knowledge 38%, AI Operations 22%, each with a list of objectives (10, 8 and 4 when read). The builder re-fetches the page and copies the objective wording and logistics from it. No passing score was shown; keep "Not officially published". The guide today lists five domains and older logistics.

Covered elsewhere: certifications/nvidia/ai-infrastructure-operations-associate/notes/01-gpu-fundamentals.md (GPU architecture, nvidia-smi, DCGM), certifications/nvidia/ai-infrastructure-operations-associate/notes/02-container-management.md (containers, NGC), certifications/nvidia/ai-infrastructure-operations-associate/notes/03-kubernetes-ops.md (GPU Operator, scheduling), certifications/nvidia/ai-infrastructure-operations-associate/notes/04-troubleshooting.md (GPU faults, monitoring), certifications/nvidia/ai-infrastructure-operations-associate/scenarios.md (operations scenarios), certifications/practice-questions/nvidia-ai-infrastructure-operations-associate.md (30 questions weighted to the old domains), certifications/practice-questions/nvidia-ai-infrastructure-professional.md (only links to this bank), certifications/README.md (hub row), certifications/nvidia/README.md (hub row), certifications/certs.json (registry entry), careers/certifications/ai-certifications-guide.md (price row), docs/content-gaps-2026-11-25.md (the review that found the mismatch), certifications/nvidia/ai-networking-professional/notes/01-ai-data-center-design.md (data center design, DPU), certifications/nvidia/ai-networking-professional/notes/02-spectrum-networking.md (BlueField, AI networking), certifications/nvidia/ai-networking-professional/flashcards.csv (DPU cards), certifications/nvidia/ai-infrastructure-professional/notes/02-gpu-clusters.md (clusters, power and cooling, Slurm), certifications/nvidia/ai-infrastructure-professional/notes/04-job-scheduling.md (job scheduling), certifications/nvidia/genai-llms-associate/notes/05-deployment-inference.md (NVIDIA inference software), certifications/nvidia/ai-operations-professional/notes/01-mlops-lifecycle.md (AI lifecycle and NVIDIA software), explainers/compute/ai-hardware-landscape.md (AI accelerators), explainers/compute/cost-of-training.md (energy and data centres), explainers/ecosystem/open-source-stack.md (software stack, schedulers)

What is missing is only this guide's own correct blueprint, logistics and a map from each objective to study material. This item does not write new notes.

Lines the change builds on:
> certifications/nvidia/ai-infrastructure-operations-associate/README.md:9: **Number of Questions:** 50-60 questions
> certifications/nvidia/ai-infrastructure-operations-associate/README.md:11: **Cost:** $135 USD
> certifications/nvidia/ai-infrastructure-operations-associate/README.md:13: **Prerequisites:** Basic understanding of Linux administration and data center operations
> certifications/nvidia/ai-infrastructure-operations-associate/README.md:15: ## Exam Domains
> certifications/nvidia/ai-infrastructure-operations-associate/README.md:17: ### Domain 1: GPU Fundamentals and Monitoring (25%)
> certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md:2: last-updated: 2026-05-03
> certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md:11: **Questions:** 50-60 questions
> certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md:13: **Cost:** $135 USD
> certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md:17: ## Exam Domains
> certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md:27: ## Domain 1: GPU Fundamentals and Monitoring
> certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md:188: ## Domain 4: Infrastructure Management
> certifications/nvidia/ai-infrastructure-operations-associate/practice-plan.md:5: ### Week 1: GPU Fundamentals and Monitoring
> certifications/nvidia/ai-infrastructure-operations-associate/strategy.md:49: - 60 minutes for 50-60 questions
> certifications/nvidia/ai-infrastructure-operations-associate/flashcards.csv:3: How many questions are on the NVIDIA Certified Associate - AI Infrastructure Operations (NCA-AIIO) exam?,50-60 questions,exam-logistics
> certifications/nvidia/ai-infrastructure-operations-associate/flashcards.csv:5: What does the NVIDIA Certified Associate - AI Infrastructure Operations (NCA-AIIO) exam cost?,$135 USD,exam-logistics
> certifications/practice-questions/nvidia-ai-infrastructure-operations-associate.md:8: 30 questions for NCA-AIIO prep, weighted toward GPU fundamentals and monitoring (25%) and container and runtime management (25%), then Kubernetes GPU operations (20%).
> careers/certifications/ai-certifications-guide.md:70: | AI Infrastructure and Operations Associate (NCA-AIIO) | Associate | $135 | 2 years | [Guide](../../certifications/nvidia/ai-infrastructure-operations-associate/README.md) |

Changes:

1. README.md: correct the logistics lines (50 questions, $125 USD, the vendor's prerequisite). Replace `## Exam Domains` and its five subsections with `## Exam Blueprint` (copy the shape of the section of that name in `certifications/nvidia/ai-networking-professional/README.md`), citing the URL and "read 2026-12-03", with the three areas, weights and every objective from the page. For each objective, link the existing page that covers it (the guide's own notes first, then the pages listed above, after reading them) or write "not yet covered in this guide". Do not claim coverage a linked page does not give. Add one sentence saying the four notes pages and most practice material lean to operations topics and do not cover the whole blueprint.
2. fact-sheet.md: set `last-updated: 2026-12-03`; correct questions to 50 and cost to $125 USD; replace the domain table with the three areas and weights plus the URL; rename the `## Domain N: ...` headings to plain topic headings, keeping their technical content unchanged.
3. practice-plan.md and strategy.md: add a short note with the three weights and tell the reader to give time to Essential AI Knowledge and AI Infrastructure using the links in the README map; fix the time-management lines to 50 questions in 60 minutes.
4. flashcards.csv (hand-written deck, not in `certifications/flashcards-generated.txt`): change only the two logistics answers (50 questions, $125 USD).
5. Practice bank: change only the intro sentence at line 8, so it says the 30 questions cover mainly GPU monitoring, containers, Kubernetes and troubleshooting and are not weighted to the current blueprint (40/38/22); set its `last-updated` to 2026-12-03.
6. ai-certifications-guide.md line 70: $135 to $125.

Say nothing about availability or retirement. Do not edit notes, scenarios or generated hubs.

### Done when

- `grep -qF '## Exam Blueprint' certifications/nvidia/ai-infrastructure-operations-associate/README.md`
- `grep -qF 'Essential AI Knowledge' certifications/nvidia/ai-infrastructure-operations-associate/README.md`
- `grep -qF 'Essential AI Knowledge' certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md`
- `grep -qF 'Essential AI Knowledge' certifications/nvidia/ai-infrastructure-operations-associate/practice-plan.md`
- `grep -qF 'Essential AI Knowledge' certifications/nvidia/ai-infrastructure-operations-associate/strategy.md`
- `grep -qF '125 USD' certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md`
- `grep -qF '125 USD' certifications/nvidia/ai-infrastructure-operations-associate/flashcards.csv`
- `grep -qF 'last-updated: 2026-12-26' certifications/nvidia/ai-infrastructure-operations-associate/fact-sheet.md`
- `python3 scripts/build_flashcards.py --check`
- `python3 scripts/check_links.py`

## Q-007: Re-map the NCA-GENL guide to NVIDIA's five-area exam blueprint

- status: done
- added: 2026-12-04
- source: docs/content-gaps-2026-11-25.md, Wave 1 table row "NCA-GENL" (guide teaches 6 domains; vendor page shows 5 areas)
- allow: `certifications/nvidia/genai-llms-associate/README.md`, `certifications/nvidia/genai-llms-associate/fact-sheet.md`, `certifications/nvidia/genai-llms-associate/practice-plan.md`, `certifications/nvidia/genai-llms-associate/strategy.md`, `certifications/nvidia/genai-llms-associate/flashcards.csv`, `certifications/practice-questions/nvidia-genai-llms-associate.md`
- result: 2026-12-07 loop/queue-q-007 (not pushed) - done-when + gate passed, reviewer approved: Five-area blueprint with weights and an honest objective-to-material map; only spec-listed edits, links resolve, no inve

### Spec

Source of truth: https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-associate/ (fetched 2026-12-04). It shows: code NCA-GENL, 1 hour, 50-60 multiple-choice questions, $125, valid for two years, English, prerequisite "A basic understanding of generative AI and large language models", and five weighted areas, each with a list of objectives: Core Machine Learning and AI Knowledge 30%, Software Development 24%, Experimentation 22%, Data Analysis 14%, Trustworthy AI 10%. No passing score was shown. The builder re-fetches the page and copies the objective wording from it. The guide today lists six domains with different names and weights.

Covered elsewhere: certifications/nvidia/genai-llms-associate/notes/01-transformer-architecture.md (transformers), certifications/nvidia/genai-llms-associate/notes/02-prompt-engineering.md (prompting), certifications/nvidia/genai-llms-associate/notes/03-rag-vector-databases.md (RAG, embeddings), certifications/nvidia/genai-llms-associate/notes/04-fine-tuning-customization.md (fine-tuning, RLHF), certifications/nvidia/genai-llms-associate/notes/05-deployment-inference.md (serving), certifications/nvidia/genai-llms-associate/notes/06-ethics-responsible-ai.md (bias, safety), certifications/nvidia/genai-llms-associate/scenarios.md (scenarios on the old domains), certifications/practice-questions/nvidia-genai-llms-associate.md (30 questions weighted to the old domains), certifications/practice-questions/nvidia-genai-llms-professional.md (only links to this bank), certifications/README.md (hub row), certifications/nvidia/README.md (hub row), certifications/certs.json (registry entry), careers/certifications/ai-certifications-guide.md (price row, already $125), careers/roles/ai-engineer-roadmap.md (suggests the cert), docs/content-gaps-2026-11-25.md (the review that found the mismatch), certifications/nvidia/generative-ai-multimodal-associate/notes/01-core-ml-and-ai-knowledge.md (core ML), certifications/nvidia/generative-ai-multimodal-associate/notes/02-data-analysis.md (data analysis and visualization), certifications/nvidia/generative-ai-multimodal-associate/notes/03-experimentation.md (experimentation), certifications/nvidia/generative-ai-multimodal-associate/notes/04-multimodal-data.md (spaCy, NumPy, RAG), certifications/nvidia/generative-ai-multimodal-associate/notes/06-software-development.md (software development), certifications/nvidia/generative-ai-multimodal-associate/notes/07-trustworthy-ai.md (trustworthy AI), certifications/nvidia/genai-llms-professional/notes/evaluation-and-benchmarking.md (benchmarking), certifications/nvidia/genai-llms-professional/notes/fine-tuning-at-scale.md (dataset preparation, training), learn/concepts/what-is-machine-learning.md (ML basics), learn/concepts/feature-engineering-and-data-prep.md (feature engineering), learn/concepts/training-validation-and-overfitting.md (validation), learn/concepts/embeddings-and-vector-search.md (embeddings), learn/concepts/rag-explained.md (RAG), learn/concepts/prompt-engineering.md (prompting), learn/concepts/evals-for-llms.md (evaluating models), safety/governance/responsible-ai-basics.md (ethical principles), safety/governance/bias-and-fairness-testing.md (bias), safety/governance/privacy-and-data-protection-with-ai.md (privacy and consent)

What is missing is only this guide's own correct blueprint and a map from each objective to study material. This item does not write new notes.

Lines the change builds on:
> certifications/nvidia/genai-llms-associate/README.md:12: - **Passing Score:** 70% (scaled scoring)
> certifications/nvidia/genai-llms-associate/README.md:16: - **Prerequisites:** None (foundational AI/ML knowledge recommended)
> certifications/nvidia/genai-llms-associate/README.md:18: ## Exam Domains
> certifications/nvidia/genai-llms-associate/README.md:20: ### Domain 1: LLM Fundamentals (25%)
> certifications/nvidia/genai-llms-associate/README.md:114: ### Domain 6: Ethics and Responsible AI (10%)
> certifications/nvidia/genai-llms-associate/fact-sheet.md:2: last-updated: 2026-10-22
> certifications/nvidia/genai-llms-associate/fact-sheet.md:13: **Passing Score:** 70% (scaled scoring)
> certifications/nvidia/genai-llms-associate/fact-sheet.md:34: ## Domain 1: LLM Fundamentals (25%)
> certifications/nvidia/genai-llms-associate/fact-sheet.md:427: ## Domain 6: Ethics and Responsible AI (10%)
> certifications/nvidia/genai-llms-associate/practice-plan.md:5: ### Week 1: LLM Fundamentals - Architecture and Theory
> certifications/nvidia/genai-llms-associate/strategy.md:112: ### Time Management
> certifications/nvidia/genai-llms-associate/flashcards.csv:4: What is the passing score for NVIDIA Certified Associate - Generative AI and LLMs (NCA-GENL)?,70% (scaled scoring),exam-logistics
> certifications/practice-questions/nvidia-genai-llms-associate.md:8: 30 questions for NCA-GENL prep, weighted toward LLM fundamentals (25%), prompt engineering (20%), and RAG and vector databases (20%).

Changes:

1. README.md: change the passing score line to "Not officially published" and the prerequisite line to the vendor's wording. Replace `## Exam Domains` and its six domain subsections (up to `## Core Technologies and Tools`) with `## Exam Blueprint` (copy the shape of the section of that name in `certifications/nvidia/ai-networking-professional/README.md`), citing the URL and "read 2026-12-04", with the five areas, weights and every objective from the page. For each objective, link an existing page that covers it (the guide's own notes first, then the pages listed above, after reading them) or write "not yet covered in this guide". Do not claim coverage a linked page does not give.
2. fact-sheet.md: set `last-updated: 2026-12-04`; change the passing score to "Not officially published"; add a short blueprint table with the five areas, weights and the URL before the first topic section; rename the six `## Domain N: ... (N%)` headings to plain topic headings without weights, keeping their technical content unchanged. Fix any in-page links to the renamed headings.
3. practice-plan.md and strategy.md: add a short note listing the five areas with weights, linking the README map, and saying the existing weekly schedule and tips are organised by topic, not by the blueprint.
4. flashcards.csv (not listed in `certifications/flashcards-generated.txt`): change only the passing-score answer on line 4 to "Not officially published".
5. Practice bank: change only the intro sentence at line 8, so it says the 30 questions are organised around LLM topics and are not weighted to the five-area blueprint (30/24/22/14/10), naming Core Machine Learning and AI Knowledge; set its `last-updated` to 2026-12-04.

Leave duration, question count, price and delivery lines as they are unless the re-fetched page contradicts them. Say nothing about availability or retirement. Do not edit notes, scenarios or hubs.

### Done when

- `grep -qF '## Exam Blueprint' certifications/nvidia/genai-llms-associate/README.md`
- `grep -qF 'Core Machine Learning and AI Knowledge' certifications/nvidia/genai-llms-associate/README.md`
- `grep -qF 'Core Machine Learning and AI Knowledge' certifications/nvidia/genai-llms-associate/fact-sheet.md`
- `grep -qF 'Core Machine Learning and AI Knowledge' certifications/nvidia/genai-llms-associate/practice-plan.md`
- `grep -qF 'Core Machine Learning and AI Knowledge' certifications/nvidia/genai-llms-associate/strategy.md`
- `grep -qF 'Core Machine Learning and AI Knowledge' certifications/practice-questions/nvidia-genai-llms-associate.md`
- `grep -qF 'Not officially published' certifications/nvidia/genai-llms-associate/flashcards.csv`
- `grep -qF 'last-updated: 2026-12-04' certifications/nvidia/genai-llms-associate/fact-sheet.md`
- `python3 scripts/build_flashcards.py --check`
- `python3 scripts/check_links.py`

## Q-008: Which hands-on projects back which cert guides

- status: done
- added: 2026-12-06
- source: docs/content-gaps-2026-11-25.md, Wave 4 "labs by cert" ("a hand-kept page is loop work"; a section in `careers/certifications/ai-certifications-guide.md` is one of the two targets it names)
- allow: `careers/certifications/ai-certifications-guide.md`
- result: 2026-12-08 loop/queue-q-008 (not pushed) - done-when + gate passed, reviewer approved: Every row matches a link or Certs line already in the repo, the "Why" cells come from each project's summary, links pass

### Spec

The review found that 9 files under `certifications/` link to `build/projects/` but no page says which of the 13 projects serve which guides. The guide's only project pointer is one sentence in step 3 of "How to prepare efficiently", linking just `chatbot-in-an-afternoon.md`. Searched the repo (`labs-by-cert`, `which projects`, `hands-on projects`, `build/projects/` under certifications/): no labs-by-cert page exists. The generator the sibling sites use (`.github/scripts/build-lab-map.py`) is out of scope; this item is the hand-kept page the review allows. No vendor facts: every mapping must come from a link or "Certs" line already in the repo.

Covered elsewhere: careers/certifications/ai-certifications-guide.md (line 125: one sentence linking only the chatbot project), build/projects/build-claude-agent-with-mcp.md (its own "Certs" line: Anthropic Architect and Developer Foundations), build/projects/fine-tune-with-lora.md (its Certs line: NCP-AII, Databricks ML Professional), build/projects/run-llama-on-single-gpu.md (its Certs line: NCP-AII, NCP-AIO), build/projects/set-up-eval-harness.md (its Certs line: CCDV-F, NCP-AIO), certifications/aws/professional/genai-developer-aip-c01/practice-plan.md (links the RAG, eval harness and MCP projects), certifications/azure/ai-103/notes/02-generative-ai-and-agents.md (links evaluate-an-agent), certifications/azure/ai-103/notes/04-text-analysis-and-speech.md (links voice-agent), certifications/azure/ai-103/notes/05-information-extraction.md (links build-rag-pipeline), certifications/oracle/oci-generative-ai-professional/README.md (links build-rag-pipeline), certifications/oracle/oci-generative-ai-professional/fact-sheet.md (same), certifications/oracle/oci-generative-ai-professional/notes/03-building-llm-applications.md (same), certifications/practice-questions/oracle-oci-generative-ai-professional.md (RAG project), docs/content-gaps-2026-11-25.md (the review). Each covers one project or one guide; none gives the whole map, which is what the item adds.

Lines the change builds on:
> careers/certifications/ai-certifications-guide.md:121: ## How to prepare efficiently
> careers/certifications/ai-certifications-guide.md:125: 3. **Get hands-on** with the vendor's console or API. Scenario questions reward people who have actually built something. The projects in [build/](../../build/projects/chatbot-in-an-afternoon.md) double as exam preparation for the developer-level exams.
> careers/certifications/ai-certifications-guide.md:129: ## Are certifications worth it?

Insert, between the end of "How to prepare efficiently" (after line 127) and line 129, a new section `## Which hands-on projects back which guides` with a short intro and one table (columns: Project, Guides that link it, Why it helps). Build it only from links that exist today: run `git grep -n "build/projects/" -- certifications` and read each project's "Next steps" section (`grep -n "Certs" build/projects/*.md`), then list for each of the 13 files in `git ls-files build/projects` the guides that link it or that its own page names, with a link to each guide README (relative paths from `careers/certifications/`, e.g. `../../certifications/nvidia/ai-infrastructure-professional/README.md`) and the project (`../../build/projects/<file>.md`). A project with no guide linking it gets the row text "No guide links this yet" rather than an invented mapping. The "Why it helps" cell is one clause drawn from the project page itself (for example the run-llama project serves the self-hosted serving topics), not a claim about exam content. Add one sentence: the table lists links that exist on this site, not the vendor's exam objectives, so check the guide's blueprint. Do not change other text. Run the link checker.

### Done when

- `grep -qF '## Which hands-on projects back which guides' careers/certifications/ai-certifications-guide.md`
- `grep -qF 'build/projects/run-llama-on-single-gpu.md' careers/certifications/ai-certifications-guide.md`
- `grep -qF 'build/projects/set-up-eval-harness.md' careers/certifications/ai-certifications-guide.md`
- `grep -qF 'build/projects/build-rag-pipeline.md' careers/certifications/ai-certifications-guide.md`
- `python3 scripts/check_links.py`

## Q-009: Jailbreaks versus prompt injection section in "Prompt Injection Explained"

- status: done
- added: 2026-12-21
- source: docs/content-gaps-2026-11-25.md, Wave 5 "Jailbreaks as their own page (claim 5): only if the prompt-injection pages cannot take a 'Jailbreaks versus prompt injection' section; prefer the section."
- allow: `safety/security/prompt-injection-explained.md`
- result: 2026-12-22 loop/queue-q-009 (not pushed) - done-when + gate passed, reviewer approved: Adds the specified jailbreak vs injection section, grounded in the site's own pages, links resolve, no other text change

### Spec

Today `safety/security/prompt-injection-explained.md` never uses the word "jailbreak" (grep of `safety/` for `[Jj]ailbreak` shows hits only in ai-risk-assessment.md:42, ai-threat-modeling.md:129, llm-red-teaming.md:15,19,88,206, owasp-llm-top-10.md:274,286 and prompt-injection-defense.md:171,172). Those pages use the word as a given; none says how a jailbreak differs from prompt injection, so a reader who meets both terms (cert notes, Model Armor, Prompt Shields) has no place on the site that separates them. This item adds a short section to the explainer. No vendor facts: it only reuses what the site's own pages say.

Covered elsewhere: safety/security/llm-red-teaming.md (line 19 table row "Model behavior | Produces harmful content, complies with a jailbreak | Model provider, plus your system prompt"; line 88 DAN role-play example in the attack library), safety/security/ai-threat-modeling.md (line 129: teams over-rate jailbreaks and under-rate retrieval authorization bugs), safety/security/owasp-llm-top-10.md (links the GCG paper as automated jailbreaks, Prompt Shields link), safety/security/prompt-injection-defense.md (lines 171-172: Prompt Shields and Model Armor rows), safety/governance/ai-risk-assessment.md (line 42: risk table lists both), papers/techniques/127-gcg-adversarial-attacks/summary.md (optimized jailbreak suffixes), certifications/anthropic/claude-certified-architect-professional/notes/08-governance-safety-and-risk-management.md (line 89: one-line cert definition of jailbreak, "the user tries to talk the model out of its constraints"), certifications/nvidia/genai-llms-associate/notes/06-ethics-responsible-ai.md (line 267: one-line glossary), certifications/azure/genai/notes/responsible-ai-model-deployment.md (line 100: Jailbreaking subsection for the Azure exam). None compares the two terms or says which controls stop which.

Lines the change builds on:
> safety/security/prompt-injection-explained.md:42: ## Two flavors
> safety/security/prompt-injection-explained.md:71: Nobody typed anything malicious into the chat. The payload arrived through the data.
> safety/security/prompt-injection-explained.md:73: ## Where indirect injection hides

Insert after line 71 and before line 73 a new heading `## Jailbreaks versus prompt injection` (about 150-250 words plus one table), covering:

- A two-row-per-question table with columns Jailbreak and Prompt injection, rows: what the attacker wants (the model to break its own safety rules versus the model to follow the attacker's instructions instead of the application's), who attacks (the user versus the user or a third party through data), what is crossed (the model's refusal policy versus the application's trust boundary), who owns the fix (the model provider plus your system prompt, as llm-red-teaming.md:19 says, versus your application's permissions and tool design), and a typical example (the DAN role play from llm-red-teaming.md:88 versus the email example above).
- One paragraph: the two overlap (a jailbreak string can be the payload of an injection, and a direct injection that makes the model reveal its system prompt is not about harmful content), so name the control, not the label: refusal training and output filters for jailbreaks; least privilege, separating data from actions and human approval for injection (link `prompt-injection-defense.md`).
- One sentence linking `llm-red-teaming.md` for the attack library, one linking `owasp-llm-top-10.md`, and one linking `../../papers/techniques/127-gcg-adversarial-attacks/summary.md` as an example of automated jailbreaks.

Do not change other text. Run the link checker.

### Done when

- `grep -qF '## Jailbreaks versus prompt injection' safety/security/prompt-injection-explained.md`
- `grep -qF 'llm-red-teaming.md' safety/security/prompt-injection-explained.md`
- `grep -qF '127-gcg-adversarial-attacks/summary.md' safety/security/prompt-injection-explained.md`
- `python3 scripts/check_links.py`

## Q-010: Symptom-to-cause table for vLLM KV cache preemption in the Llama project

- status: approved
- added: 2026-12-21
- source: docs/content-gaps-2026-11-25.md, Wave 5 "Debugging self-hosted inference: out of memory and latency" (the vLLM flags are listed in Step 6 of the Llama project without a symptom-to-cause table. Cite vLLM docs.)
- allow: `build/projects/run-llama-on-single-gpu.md`

### Spec

An earlier version of this idea (Q-010, 2026-12-20) was refused because it claimed vLLM behaviour with no vendor URL. The fix: this item is limited to what the vLLM docs page https://docs.vllm.ai/en/latest/configuration/optimization/ (fetched 2026-12-21, "Preemption" section) states. That page shows: when the KV cache runs out of space vLLM preempts requests, and in V1 preempted requests are recomputed by default; the log warning reads "Sequence group 0 is preempted by PreemptionMode.RECOMPUTE mode because there is not enough KV cache space. This can affect the end-to-end performance. Increase gpu_memory_utilization or tensor_parallel_size to provide more KV cache memory."; the page lists these remedies: increase `gpu_memory_utilization`, increase `tensor_parallel_size` (shards weights and frees memory for the KV cache, with possible synchronization overhead), decrease `max_num_seqs` or `max_num_batched_tokens` (fewer concurrent requests, less KV cache demand); and it says to watch the Prometheus metrics or set `disable_log_stats=False` to log the cumulative preemption count. The builder re-fetches the page and uses only its wording; leave out anything the page does not show (no default values, no claim about `--max-model-len` beyond what the page says).

Step 6 lists `--max-model-len`, `--gpu-memory-utilization` and `--tensor-parallel-size` as knobs with one line each, and nothing says what a reader sees when memory runs out or what to change first.

Covered elsewhere: build/projects/run-llama-on-single-gpu.md (Step 6 knob list, lines 150-152, no symptoms), learn/concepts/inference-servers.md (lines 111 and 114: "They don't recover from OOM" and "your model OOMs at scale. Read the load logs."; no flags), build/projects/fine-tune-with-lora.md (OOM during training, a different problem), explainers/concepts/kv-cache.md (why the cache grows, no serving flags), explainers/compute/inference-economics.md (line 36: a full KV cache stops batching helping; economics, not troubleshooting), papers/techniques/52-pagedattention-vllm/summary.md (the paging idea), build/patterns/cost-and-latency-control.md (API cost levers, not self-hosting).

Lines the change builds on:
> build/projects/run-llama-on-single-gpu.md:146: ## Step 6: Production knobs
> build/projects/run-llama-on-single-gpu.md:152: - **`--tensor-parallel-size`** - split across N GPUs. Only worth it for big models.
> build/projects/run-llama-on-single-gpu.md:158: ## Verification

Insert after line 156 (the end of the Step 6 list) and before line 158 a new heading `### When requests slow down: KV cache preemption` with:

- A table with columns Symptom, What it means, What to change, built only from the docs page above: the preemption warning in the server log (KV cache full, preempted requests are recomputed, so latency rises); remedies in the order the docs give them (raise `gpu_memory_utilization`, raise `tensor_parallel_size` with a note it adds synchronization overhead and the page's own caution, lower `max_num_seqs` or `max_num_batched_tokens`).
- One sentence on how to confirm: the cumulative preemption count in the logs (`disable_log_stats=False`) or the Prometheus metrics, per the docs page.
- One sentence linking `../../explainers/concepts/kv-cache.md` for why long contexts and many users grow the cache, and one linking `../../learn/concepts/inference-servers.md`.
- Add the vLLM docs URL as a link in the section text. Add a Verification bullet: "No preemption warnings appear in the server log during the Step 5 benchmark".

Do not change other text. Run the link checker.

### Done when

- `grep -qF '### When requests slow down: KV cache preemption' build/projects/run-llama-on-single-gpu.md`
- `grep -qF 'docs.vllm.ai/en/latest/configuration/optimization' build/projects/run-llama-on-single-gpu.md`
- `grep -qF 'max_num_seqs' build/projects/run-llama-on-single-gpu.md`
- `grep -qF 'kv-cache.md' build/projects/run-llama-on-single-gpu.md`
- `python3 scripts/check_links.py`

## Q-011: Two real incidents walked through the lifecycle in "AI Incident Response"

- status: approved
- added: 2026-12-22
- source: docs/content-gaps-2026-11-25.md, Wave 5 "AI incident case studies" (the review says `safety/security/ai-incident-response.md` "cites the AI Incident Database but walks through no real case"; this item deepens that page instead of adding a new one)
- allow: `safety/security/ai-incident-response.md`

### Spec

`safety/security/ai-incident-response.md` has the lifecycle table, a severity scale and a tabletop suggestion, but its `## Practice` section names only invented scenarios ("agent emailed a customer list to the wrong address; chatbot told a user something dangerous"), and the page links no real case. The review's proposed new page (`ai-incident-case-studies.md`) would need a generated hub row, header lines and count checks; a short section on the existing page gives the same value with one file. No new vendor or outside facts: the section uses only the two cases that the site already states and cites, and the builder must not add details beyond these lines.

Covered elsewhere: work/enablement/acceptable-use-policy.md (line 19: Samsung engineers pasted source code and meeting notes into ChatGPT in April 2023, Samsung banned generative AI tools on company devices in May 2023; line 134: Moffatt v. Air Canada, a tribunal held Air Canada liable for wrong refund information its website chatbot gave; sources at lines 161 and 170), work/use-cases/customer-support-automation.md (line 13: the Air Canada case in one bullet; source line 120), work/playbooks/for-support-and-ops.md (line 13: one bullet; source line 139), docs/content-gaps-2026-11-25.md (the review). Those pages state each case in one or two sentences as a policy or liability point; none maps a case onto the incident lifecycle, the failure class or the control that would have caught it, which is what this item adds. Searched 'Chevrolet' and 'DPD': no hits in the repo, so do not add them (that would need primary sources the builder cannot cite from here).

Lines the change builds on:
> safety/security/ai-incident-response.md:20: ## The lifecycle
> safety/security/ai-incident-response.md:41: ## Practice
> safety/security/ai-incident-response.md:43: Run a tabletop exercise each half year: pick a scenario (agent emailed a customer list to the wrong address; chatbot told a user something dangerous), and walk through who does what. Time how long it takes to disable the feature. Fix whatever blocked you. See also [agent security](agent-security.md) and [LLM red teaming](llm-red-teaming.md).
> safety/security/ai-incident-response.md:45: ## Common mistakes

Insert after line 43 and before line 45 a new heading `## Two real incidents, walked through the lifecycle` (about 200-300 words plus one table):

- A table with columns Case, What happened (one sentence, only as stated in work/enablement/acceptable-use-policy.md lines 19 and 134), Failure class, Lifecycle phase that would have caught it, Control. Rows: Samsung 2023 (failure class: staff data leak into a third-party tool through missing policy and approved alternative; phase Prepare; control: an acceptable-use rule plus an approved tool, the page's own wording "no clear rule and no approved alternative") and Moffatt v. Air Canada 2024 (failure class: customer-facing chatbot stated a policy that did not exist, and the company owned the statement; phase Detect, then Learn; control: sampled review of answers against the real policy and adding the failing question to the eval set, per the Recover row).
- One paragraph on the lesson both share: neither needed an attacker, which is why the page's "wider than breaches" point matters, and the severity scale would rate them at different levels (say which level each fits and why, using the scale's own examples at lines 36-39).
- Link the two cases to `../../work/enablement/acceptable-use-policy.md` (relative path, for the policy and sources), link `../../work/use-cases/customer-support-automation.md`, and copy the two source URLs from acceptable-use-policy.md lines 161 and 170 into the page's `## Sources` list (Bloomberg, McCarthy Tetrault) as text lines in the page's existing format, marked "(cited on the linked page)" rather than "fetched".
- Add one sentence to `## Practice`-adjacent text: "Replay either case as your tabletop scenario." Do not change other text, not the frontmatter or the `Last reviewed` line.

Run the link checker.

### Done when

- `grep -qF '## Two real incidents, walked through the lifecycle' safety/security/ai-incident-response.md`
- `grep -qF 'Moffatt' safety/security/ai-incident-response.md`
- `grep -qF 'Samsung' safety/security/ai-incident-response.md`
- `grep -qF 'work/enablement/acceptable-use-policy.md' safety/security/ai-incident-response.md`
- `python3 scripts/check_links.py`

## Q-012: Images and audio as tokens, with a worked image-token count, in "Tokenization"

- status: approved
- added: 2026-12-27
- source: docs/GAPS.md "Queued: explainers", Concepts line "multimodal tokenization (how images and audio become tokens)" (line 134; also TODO.md line 186-187)
- allow: `explainers/concepts/tokenization.md`

### Spec

`explainers/concepts/tokenization.md` is about text only: its single mention of patches is the Byte Latent Transformer's byte patches, and the page never says how an image or audio clip becomes tokens or what that does to cost. Grepped `explainers/concepts/` for `28`, `visual token`, `patch`, `image` (case-insensitive): the only hits are open-vs-closed-weights.md:107 (unrelated, "patched") and the byte-patch lines in tokenization.md (92, 97, 104, 122). Grepped the whole repo for `visual token` and `⌈`: one hit, papers/techniques/104-genie/summary.md:53. This item adds one section to the explainer and nothing else.

Covered elsewhere: certifications/anthropic/claude-certified-developer-foundations/notes/05-files-api-citations-and-pdfs.md (line 96: one bullet, "Image tokens are billed; a 1080p image costs roughly thousands of tokens depending on detail level", no formula), papers/multimodal/46-llava/summary.md (line 52: visual tokens fed to the LLM, architecture of one model), papers/architectures/11-vision-transformer/summary.md (image patches in a ViT), papers/image-generation/89-vq-vae/summary.md (line 170: images as token sequences via a discrete codebook), papers/multimodal/121-audiolm/summary.md (audio tokens, semantic plus acoustic), learn/concepts/speech-ai-asr-and-tts.md (line 15: TTS over audio tokens, one sentence), build/projects/voice-agent.md (line 34: audio tokens priced above text, one table cell), certifications/nvidia/genai-llms-professional/notes/advanced-llm-architecture.md (lines 163, 169: image tokens projected into the LLM embedding space), papers/language-models/30-claude-3.5-sonnet/summary.md (line 269: screenshots are image tokens). None gives a reader-level explanation of the patch-to-token idea with a worked count; that is what this item adds.

Vendor source: https://platform.claude.com/docs/en/build-with-claude/vision, section "Resolution and token cost" (fetched 2026-12-27). It shows: "Each patch is a 28×28-pixel block of the image, referred to as a visual token. An image, therefore, costs ⌈width / 28⌉ × ⌈height / 28⌉ visual tokens"; images above a model's limits are downscaled; a table with 200x200 px = 64 tokens and 1000x1000 px = 1,296 tokens on both tiers; 1920x1080 px = 1,560 tokens on the standard tier (downsized to 1456x819) and 2,691 on the high-resolution tier (not resized); the high-resolution tier (Claude 4.7 and later) has a 2,576 px long edge and 4,784 max visual tokens, the standard tier 1,568 px and 1,568. The builder re-fetches the page and uses only figures it shows; if a number differs, use the page's.

Lines the change builds on:
> explainers/concepts/tokenization.md:87: ## Byte-level and tokenizer-free approaches
> explainers/concepts/tokenization.md:100: As of September 2026 these remain research directions rather than the production default; the frontier models listed in this repo's [model family explainers](../model-families/gpt.md) all still ship with subword tokenizers.
> explainers/concepts/tokenization.md:102: ## What to watch
> explainers/concepts/tokenization.md:117: ## Sources

Insert after line 100 and before line 102 a new heading `## Images and audio become tokens too` (about 200-300 words, one small table):

- The idea in two sentences: for images the model cuts the picture into fixed-size patches and each patch becomes one token (the "visual token"), so cost is set by pixel area, not by what the picture shows; link `../../papers/architectures/11-vision-transformer/summary.md` for the patch idea and `../../papers/multimodal/46-llava/summary.md` for visual tokens fed to a language model.
- Worked count from the vendor page: Claude's formula `ceil(width / 28) x ceil(height / 28)`; a table of 200x200 (64), 1000x1000 (1,296) and 1920x1080 on the standard tier (1,560, downsized to 1456x819) versus the high-resolution tier (2,691), each cell as the page shows it. One sentence: a downscale cap bounds the cost, and the same picture can cost very different token counts on different models, which ties back to "token counts are not comparable across models" above. Label it as one vendor's rule, not a universal one.
- Audio, in one short paragraph without vendor numbers: speech can be turned into discrete audio tokens by a learned codec so a language-style model can generate them, link `../../papers/multimodal/121-audiolm/summary.md` and `../../learn/concepts/speech-ai-asr-and-tts.md`; say audio is priced differently from text and point to `../../build/projects/voice-agent.md` (line 34) rather than quoting a price.

Add the vision docs URL to `## Sources` with "accessed 2026-12-27". Do not change other text, not the `Last reviewed` line. Run the link checker.

### Done when

- `grep -qF '## Images and audio become tokens too' explainers/concepts/tokenization.md`
- `grep -qF 'platform.claude.com/docs/en/build-with-claude/vision' explainers/concepts/tokenization.md`
- `grep -qF '1,296' explainers/concepts/tokenization.md`
- `grep -qF '11-vision-transformer/summary.md' explainers/concepts/tokenization.md`
- `grep -qF '121-audiolm/summary.md' explainers/concepts/tokenization.md`
- `python3 scripts/check_links.py`
