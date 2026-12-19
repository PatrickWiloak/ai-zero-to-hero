---
last-updated: 2026-12-19
---

# Databricks Machine Learning Associate - Fact Sheet

> **Changed 2026-12-09.** New exam version: 45 scored questions (was 48), English only for now, Optuna replaces Hyperopt, AutoML objectives removed, SHAP, feature selection, autologging and monitoring added, weights now 36 / 20 / 31 / 13. Checked 2026-12-19 against the December 2026 exam guide.

## Exam Overview

**Exam Name:** Databricks Certified Machine Learning Associate
**Duration:** 90 minutes
**Questions:** 45 scored multiple-choice and multiple-selection (up to 10 more unscored)
**Passing Score:** Not published by Databricks
**Cost:** $200 USD plus applicable taxes (exam guide, checked 2026-12-19); each retake is full price, after 14 days
**Delivery:** Online proctored or test center
**Languages:** English; other languages to follow
**Valid For:** 2 years

**[📖 Official Exam Page](https://www.databricks.com/learn/certification/machine-learning-associate)** - Registration and exam details
**[📖 Exam Guide PDF (December 2026)](https://www.databricks.com/sites/default/files/2026-11/Databricks-Certified-Machine-Learning-Associate-Transition-Exam-Guide-Dec-9-2026.pdf)** - The four-section outline with objectives; the exam page summary still showed the old figures on 2026-12-19, so trust the PDF
**[📖 Databricks documentation](https://docs.databricks.com/)** - The authoritative, current source

## Target Audience

Individuals who use Databricks for basic ML tasks. Databricks recommends six months of hands-on experience with the platform areas in the outline. No prerequisite.

## Section 1: Databricks Machine Learning (36%)

Full teaching: [notes/01-databricks-machine-learning.md](notes/01-databricks-machine-learning.md).

**[📖 MLOps workflow](https://docs.databricks.com/aws/en/machine-learning/mlops/mlops-workflow)** - Environments, promote code, retraining
**[📖 Runtime for ML](https://docs.databricks.com/aws/en/machine-learning/databricks-runtime-ml)** - ML runtime advantages
**[📖 Feature tables in Unity Catalog](https://docs.databricks.com/aws/en/machine-learning/feature-store/uc/feature-tables-uc)** - Create and write
**[📖 Train with feature tables](https://docs.databricks.com/aws/en/machine-learning/feature-store/train-models-with-feature-store)** - Training sets and scoring
**[📖 Online feature stores](https://docs.databricks.com/aws/en/machine-learning/feature-store/online-feature-stores)** - Real-time features
**[📖 MLflow tracking](https://docs.databricks.com/aws/en/mlflow/tracking)** - Runs, experiments, search_runs
**[📖 Models in Unity Catalog](https://docs.databricks.com/aws/en/machine-learning/manage-model-lifecycle/)** - Registry, aliases, tags
**[📖 MLflow runs](https://docs.databricks.com/aws/en/mlflow/runs)** - Compare runs in the UI
**[📖 Databricks Autologging](https://docs.databricks.com/aws/en/mlflow/databricks-autologging)** - Automatic tracking

**Key Facts:**
- Promote code, not models, "in most situations" (MLOps docs); aliases let pipelines reference Champion without edits
- Unity Catalog feature tables are shared with every workspace on the metastore; the workspace feature store is legacy
- Feature tables need a primary key and Databricks Runtime 13.2+; create with `FeatureEngineeringClient.create_table`, write with `write_table` (`mode='merge'` upserts)
- Train on the DataFrame from `TrainingSet.load_df` and log with `fe.log_model`; `fe.score_batch` needs the primary keys (plus any external columns the model was trained with); supplied columns override stored values
- Best run: `search_runs` with `order_by=["metrics.<name> ASC"]`
- Unity Catalog models: three-level names, aliases, tags; stages are not supported
- Promote a challenger with `set_registered_model_alias(name, "champion", version)`
- Compare runs: tick them on the experiment page and click Compare, or `search_runs` in code; same metric, same validation data
- Databricks Autologging calls `mlflow.autolog()` for notebooks on clusters; on serverless you call it yourself
- AutoML is no longer an objective (December 2026 guide)

## Section 2: Data Processing (20%)

Full teaching: [notes/02-data-processing.md](notes/02-data-processing.md).

**[📖 dbutils.data.summarize](https://docs.databricks.com/aws/en/dev-tools/databricks-utils)** - Notebook data summaries
**[📖 Spark ML features](https://spark.apache.org/docs/latest/ml-features.html)** - StringIndexer, OneHotEncoder, Imputer

**Key Facts:**
- `df.summary()` returns count, mean, stddev, min, quartiles, max; counts skip nulls
- Outliers: standard deviation rule (assumes bell shape) or IQR rule (Q1 - 1.5 IQR, Q3 + 1.5 IQR; robust to skew)
- Impute: mean for symmetric continuous, median for skewed, mode for categorical
- One-hot encoding: nominal, low-cardinality, numeric models; not for ordinal or very high cardinality
- Log transform: right-skewed positive data across orders of magnitude

## Section 3: Model Development (31%)

Full teaching: [notes/03-model-development.md](notes/03-model-development.md).

**[📖 Optuna on Databricks](https://docs.databricks.com/aws/en/machine-learning/automl-hyperparam-tuning/optuna)** - MlflowStorage, MlflowSparkStudy
**[📖 SHAP](https://shap.readthedocs.io/en/latest/)** - Explaining predictions
**[📖 ML Pipelines](https://spark.apache.org/docs/latest/ml-pipeline.html)** - Transformer, Estimator, Pipeline
**[📖 ML Tuning](https://spark.apache.org/docs/latest/ml-tuning.html)** - CrossValidator, TrainValidationSplit
**[📖 Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html)** - F1, log loss, ROC AUC

**Key Facts:**
- Imbalance: cost-sensitive learning, resampling, better metrics, stratified splits
- Models trained by grid search with cross-validation = (grid combinations) x (folds); `TrainValidationSplit` = combinations x 1
- Optuna: the objective takes a `trial`, defines the space with `suggest_float` / `suggest_int` / `suggest_categorical`, and returns the score; `create_study(direction=...)`, then `study.optimize(objective, n_trials=...)`
- Choosing between model types inside the objective: `trial.suggest_categorical('regressor', ['SVR', 'RandomForestRegressor'])`
- Samplers: `TPESampler` (default, Bayesian-style), `RandomSampler`, `GridSampler`; pruners such as `MedianPruner` stop weak trials early
- Distributed on Databricks: `MlflowSparkStudy` runs trials on PySpark executors with `MlflowStorage` (MLflow 3, pre-installed in Runtime 17.1 ML and above)
- Hyperopt is unmaintained, not in Databricks Runtime ML after 16.4 LTS ML, and off the exam
- SHAP: base value plus a row's SHAP values equals its prediction; mean absolute SHAP ranks features globally
- Feature selection: rank by importance, keep the top features (`SelectFromModel`), retrain and compare the validation score
- Is ML worth it? Check data availability, the baseline to beat, and ROI
- Deep learning: unstructured data, more data, GPUs, longer training; traditional ML for tabular data
- Exponentiate predictions from a log-trained model before computing RMSE or interpreting them
- Overfitting = low training error, high validation error; underfitting = both high

## Section 4: Model Deployment and Monitoring (13%)

Full teaching: [notes/04-model-deployment.md](notes/04-model-deployment.md).

**[📖 ML lifecycle](https://docs.databricks.com/aws/en/machine-learning/concepts/ml-lifecycle)** - Real-time versus batch
**[📖 Model Serving](https://docs.databricks.com/aws/en/machine-learning/model-serving/)** - Endpoints
**[📖 Create serving endpoints](https://docs.databricks.com/aws/en/machine-learning/model-serving/create-manage-serving-endpoints)** - UI, REST, SDK
**[📖 Query custom model endpoints](https://docs.databricks.com/aws/en/machine-learning/model-serving/score-custom-model-endpoints)** - Input formats
**[📖 Serve multiple models](https://docs.databricks.com/aws/en/machine-learning/model-serving/serve-multiple-models-to-serving-endpoint)** - Traffic split
**[📖 Pipelines transform](https://docs.databricks.com/aws/en/ldp/transform)** - MLflow models in Lakeflow pipelines
**[📖 Data profiling](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/data-profiling/)** - Drift and model quality monitoring
**[📖 Custom metrics](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/data-profiling/custom-metrics)** - Aggregate, derived, drift
**[📖 Deployment patterns](https://docs.databricks.com/aws/en/machine-learning/mlops/deployment-patterns)** - Deploy code or deploy models

**Key Facts:**
- Batch for scheduled bulk scoring, real time for per-request latency, streaming for continuous events
- `mlflow.pyfunc.load_model(...).predict(pandas_df)` for in-memory batch; `mlflow.pyfunc.spark_udf` for Spark
- Lakeflow pipelines (formerly Delta Live Tables) score with `mlflow.pyfunc.spark_udf`; pipelines do not install MLflow by default
- Query formats: `dataframe_split` (recommended), `dataframe_records`, `instances`, `inputs`
- Traffic split: `traffic_config.routes` with `served_model_name` and `traffic_percentage`; not across model types
- Scale to zero is not recommended for production endpoints
- Data profiling (formerly Lakehouse Monitoring): time series, inference and snapshot profiles; drift is consecutive (previous window) or baseline (a baseline table such as training data)
- Drift statistics: numeric columns get KS, Wasserstein and PSI; categorical get chi-square, total variation, L-infinity and Jensen-Shannon; PSI of 0.2 or more is significant
- Custom metrics: aggregate (reads the table), derived (from other metrics), drift (compares two windows or the baseline)
- Deploy code is the default; deploy models when training is very expensive or hard to reproduce, or in a single workspace without CI/CD

## Exam Tips

1. Section 1 plus Section 3 are 67 percent of the exam: platform API names, tuning and metric choice
2. When two answers both "work", pick the one the current docs recommend (aliases over stages, `create_table` over any SQL shortcut, Optuna over Hyperopt)
3. Count models as combinations x folds
4. Match the metric to the cost of the mistake, not to habit
5. Choose the serving pattern from the latency requirement
