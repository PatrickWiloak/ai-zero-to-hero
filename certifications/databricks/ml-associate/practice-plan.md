# Databricks ML Associate - Study Plan

**Last reviewed:** 2026-12-19

A four-week reading and hands-on schedule built on the four official sections, with time in proportion to the weights (36 / 20 / 31 / 13, from the December 2026 exam guide). It assumes about 1 to 2 hours a day. Everything here is reading and trying things out; there are no graded exercises. Local work (scikit-learn, Optuna, SHAP, MLflow, PySpark) needs only a Python virtual environment. The Unity Catalog, feature table, serving and data profiling parts need a Databricks workspace (the exam guide names Databricks Free Edition for hands-on practice).

## Week 1: Section 1, Databricks Machine Learning (36%)

- [ ] Read [README.md](README.md) and skim [fact-sheet.md](fact-sheet.md)
- [ ] Read [notes/01-databricks-machine-learning.md](notes/01-databricks-machine-learning.md) through the feature tables section
- [ ] Read the Databricks [MLOps workflow](https://docs.databricks.com/aws/en/machine-learning/mlops/mlops-workflow) page and write down in your own words when you would promote a model instead of code
- [ ] Finish note 01: MLflow runs, registry, aliases, comparing runs and autologging
- [ ] Reproduce the MLflow OSS script in the note locally (four runs, `search_runs`, two versions, aliases, tags)
- [ ] In a workspace, train a scikit-learn model in a notebook with autologging on, then compare two runs with the Compare button

## Week 2: Section 3, Model Development (31%)

- [ ] Read [notes/03-model-development.md](notes/03-model-development.md) up to cross-validation
- [ ] Run the imbalance experiment from the note and compare accuracy, recall and F1 for yourself
- [ ] Read the Spark ML [Pipelines](https://spark.apache.org/docs/latest/ml-pipeline.html) and [Tuning](https://spark.apache.org/docs/latest/ml-tuning.html) pages
- [ ] Build the small Spark pipeline from the note in local PySpark and print the fitted stage types
- [ ] Run the Optuna objective from the note locally with TPE and random samplers, then read the Databricks [Optuna page](https://docs.databricks.com/aws/en/machine-learning/automl-hyperparam-tuning/optuna) for `MlflowSparkStudy`
- [ ] Finish note 03: counting models, metrics, exponentiating log targets, bias and variance, whether ML fits, deep learning versus traditional ML
- [ ] Run the SHAP and `SelectFromModel` examples from the note and explain one prediction out loud

## Week 3: Sections 2 and 4 (20% and 13%)

- [ ] Read [notes/02-data-processing.md](notes/02-data-processing.md); run the outlier and imputation examples on a skewed column
- [ ] Read [notes/04-model-deployment.md](notes/04-model-deployment.md)
- [ ] Score a logged model with `pyfunc.load_model` on pandas, then with `spark_udf`
- [ ] In a workspace, create a serving endpoint for a registered model and read its traffic settings
- [ ] In a workspace, create a data profile on a small predictions table (inference type if you have labels), refresh it, and query the drift metrics table
- [ ] Write one custom aggregate metric and one drift metric from the note's pattern
- [ ] Read the [deployment patterns](https://docs.databricks.com/aws/en/machine-learning/mlops/deployment-patterns) page and list when you would deploy a model instead of code

## Week 4: Review

- [ ] Read [scenarios.md](scenarios.md) and the [strategy](strategy.md) page
- [ ] Take the [practice questions](../../practice-questions/databricks-ml-associate.md) in one sitting of about an hour and read every explanation, right or wrong
- [ ] Re-read the notes for the sections where explanations surprised you
- [ ] Two weeks before the exam date, check the exam guide on the Databricks site again (the guide asks you to) for changes
