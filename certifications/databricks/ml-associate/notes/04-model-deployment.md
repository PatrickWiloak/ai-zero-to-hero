# Section 4: Model Deployment and Monitoring (13%)

**Last reviewed:** 2026-12-19

The smallest section, but it has the sharpest "which one" questions. A trained model is only useful when something calls it, and the first decision is *when* predictions are needed: on a schedule over many rows (batch), in milliseconds per request (real time), or continuously as data arrives (streaming). Once it is live, you watch it for drift. The objectives follow the [official exam guide (December 2026)](https://www.databricks.com/sites/default/files/2026-11/Databricks-Certified-Machine-Learning-Associate-Transition-Exam-Guide-Dec-9-2026.pdf), live from December 9, 2026. Batch and streaming scoring and the drift statistics below were run locally (MLflow 3.18.0, PySpark 4.3.0, scikit-learn, SciPy); anything that needs a Databricks serving endpoint or a data profile is marked not run.

**Changed 2026-12-09.** The section was "Model Deployment" (12%) and is now "Model Deployment and Monitoring" (13%). Streaming inference is now worded with Lakeflow pipelines instead of Delta Live Tables. Three objectives are new: detecting drift with Databricks data profiling, creating a custom metric, and choosing between deploying code and deploying a model.

## Batch, real-time and streaming: differences and advantages

**[📖 Machine learning lifecycle on Databricks](https://docs.databricks.com/aws/en/machine-learning/concepts/ml-lifecycle)** - The two serving patterns and the shared model artifact

| Approach | What it is | Choose it when | Cost shape |
|---|---|---|---|
| Batch | Score many rows on a schedule and write predictions to a Delta table | Predictions can be computed ahead and stored: nightly recommendations, daily forecasts | Compute only while the job runs; cheapest per prediction |
| Real time | A low-latency REST endpoint scores one request (or a few) at a time | A decision is needed at request time: fraud at checkout, live personalization | An always-available endpoint (autoscaling helps, but you pay for readiness) |
| Streaming | A continuously running pipeline scores events as they arrive | Events flow constantly and results are needed within seconds or minutes, without a per-event API call | A pipeline that runs continuously; scales with event volume |

The docs describe real-time serving as the fit for "fraud interception at transaction time, live personalization, or dynamic pricing", and batch inference as what "handles daily forecasts, nightly recommendation refreshes, and other periodic jobs". They also state that "Both patterns use the same trained model artifact", which is the important design point: you register the model once and choose the serving pattern separately, without retraining or changing governance. The decision rule for the exam: ask what latency the consumer needs. If the answer is "tomorrow morning" it is batch; "while the user waits" is real time; "as events happen, in volume" is streaming.

- **Batch inference** - scoring a whole dataset on a schedule and storing the predictions, which is the simplest and cheapest pattern when no per-request latency is required.
- **Real-time inference** - scoring individual requests through a low-latency REST endpoint such as a Model Serving endpoint.
- **Streaming inference** - scoring records continuously as they arrive in a streaming pipeline.

## Batch inference with pandas

For data that fits in memory on one machine, "use pandas to perform batch inference" is the plain version: load the registered model as a Python function with `mlflow.pyfunc.load_model`, then call `predict` on a pandas DataFrame. MLflow's `pyfunc` flavor is the generic loader that works for any logged model flavor.

**[📖 Log, load and register MLflow models](https://docs.databricks.com/aws/en/mlflow/models)** - `load_model`, `predict` and `spark_udf`

```python
# Run locally (MLflow 3.18.0): a logged scikit-learn model, loaded as a pyfunc and scored on a pandas DataFrame
m = mlflow.pyfunc.load_model(uri)          # on Databricks: "models:/catalog.schema.model@champion"
pred = m.predict(df)
print("pandas batch:", pred.shape, np.round(pred[:3], 2))
```

```
pandas batch: (100,) [-28.6   -4.29 -81.69]
```

When the data is too big for one machine, the same model becomes a Spark UDF with `mlflow.pyfunc.spark_udf` and the scoring runs distributed across the cluster. The docs example is `model_udf = mlflow.pyfunc.spark_udf(spark, model_path)` followed by `input_data.withColumn("prediction", model_udf())`. I ran the same pattern in local Spark; the prediction column matches the pandas predictions row for row (for example -28.5989 for the first row, -28.6 above):

```
|                 f0|                 f1|                 f2|         prediction|
|-1.0930615087305058|-1.4912575927056055| 0.3960067126616453|-28.598888203301765|
|  -0.65240858238702|-0.3909533751876011|0.39009332268792646|  -4.29447837152718|
```

For custom models on serving endpoints, the lifecycle page also lists `ai_query` as an efficient batch option. Databricks documents these batch tools: `ai_query`, Spark UDFs and `mlflow.pyfunc`.

- **mlflow.pyfunc.load_model** - the MLflow call that loads any logged model as a generic Python function with a `predict` method.
- **mlflow.pyfunc.spark_udf** - the MLflow call that wraps a logged model as a Spark UDF so it can score a Spark DataFrame on a cluster, in batch or streaming.

## Streaming inference with Lakeflow pipelines

A streaming job scores records as they land. The same Spark UDF works on a streaming DataFrame; I ran it against Spark's built-in `rate` source (5 rows a second for about 8 seconds) and it scored 35 rows:

```
streamed rows scored: 35
```

On Databricks the managed way to run this is a Lakeflow pipeline (Lakeflow Spark Declarative Pipelines, formerly Delta Live Tables; the old guide used the old name, the December 2026 guide says "Lakeflow pipelines"). The docs treat an MLflow model as one more transformation in the pipeline and give three steps: get the MLflow model's run ID and model name to form the model URI, define a Spark UDF from that URI, and call the UDF in your table definition. Two gotchas from the same page (dated Dec 8, 2026): "Pipelines do not install MLflow by default", so you add MLflow to the pipeline's environment dependencies; and Python UDFs in Unity Catalog-enabled pipelines are in Public Preview, so MLflow models in them are too.

**[📖 Transform data with pipelines](https://docs.databricks.com/aws/en/ldp/transform)** - The "Use MLflow models in pipelines" section, read 2026-12-19

```python
# Not run here: needs a Databricks pipeline (from the Databricks docs)
from pyspark import pipelines as dp
import mlflow

model_uri = f"runs:/{run_id}/{model_name}"
loaded_model_udf = mlflow.pyfunc.spark_udf(spark, model_uri=model_uri)

@dp.materialized_view
def model_predictions():
    return spark.read.table("<input-data>").withColumn("prediction", loaded_model_udf(<model-features>))
```

For a continuous stream you would read with `spark.readStream` into a streaming table instead of a materialized view; the scoring line is the same. Why a pipeline rather than calling a serving endpoint per event? The pipeline is managed (Databricks provisions and runs its compute), and applying the model as a UDF inside it avoids a network call to an endpoint for every record. The old guide's sample question made this point; the December 2026 guide has no streaming sample question, so treat the reasoning as background, not a quoted answer.

- **Lakeflow pipelines** - the Databricks declarative pipeline framework (Lakeflow Spark Declarative Pipelines, formerly Delta Live Tables) for managed batch and streaming pipelines, which can apply an MLflow model as a Spark UDF.
- **Structured Streaming** - Spark's streaming engine, which scores arriving records with the same DataFrame operations and UDFs as batch.

## Deploying a custom model to a model endpoint

Databricks Model Serving is the managed real-time option. The docs describe it as "highly available and low-latency", with endpoints that scale up or down with demand on serverless compute; each served model is a REST API. A *custom model* is a Python model in MLflow format (scikit-learn, XGBoost, PyTorch, Hugging Face transformers and so on) registered in Unity Catalog or the workspace registry.

**[📖 Model Serving](https://docs.databricks.com/aws/en/machine-learning/model-serving/)** - Capabilities and model types
**[📖 Create custom model serving endpoints](https://docs.databricks.com/aws/en/machine-learning/model-serving/create-manage-serving-endpoints)** - UI, REST API and SDK creation

You can create an endpoint in the Serving UI, with the REST API, or with the MLflow Deployments SDK. The shape of the request names a *served entity* (a Unity Catalog model and version), plus optional concurrency and scale-to-zero settings:

```python
# Not run here: needs a Databricks workspace (from the Databricks docs)
import mlflow
from mlflow.deployments import get_deploy_client
mlflow.set_registry_uri("databricks-uc")
client = get_deploy_client("databricks")
endpoint = client.create_endpoint(
    name="unity-catalog-model-endpoint",
    config={"served_entities": [{
        "name": "ads-entity",
        "entity_name": "catalog.schema.my-ads-model",
        "entity_version": "3",
        "min_provisioned_concurrency": 4,
        "max_provisioned_concurrency": 12,
        "scale_to_zero_enabled": False}]})
```

Permissions matter: the endpoint creator needs `USE CATALOG`, `USE SCHEMA` and `EXECUTE` on the Unity Catalog model. Scale to zero saves money when idle, but the docs say it is not recommended for production endpoints because capacity is not guaranteed and scaling back up adds a cold-start delay. While you update an endpoint, the old configuration keeps serving traffic until the new one is ready.

- **Served entity** - the model (a Unity Catalog model name and version) that a Model Serving endpoint serves, with its compute settings.
- **Scale to zero** - an endpoint setting that releases compute when idle; not recommended for production because capacity is not guaranteed and the first request is slow.

## Querying a model for real-time inference

You can query a custom model endpoint from the Serving UI, the `ai_query` SQL function, the REST API or the MLflow Deployments SDK. The request is a JSON payload, and for tabular models the docs recommend `dataframe_split`; `dataframe_records` does not guarantee column order, and the tensor formats are `instances` and `inputs`. The response is JSON with the output under `predictions`. Production clients should use machine-to-machine OAuth tokens.

**[📖 Query serving endpoints for custom models](https://docs.databricks.com/aws/en/machine-learning/model-serving/score-custom-model-endpoints)** - Input formats, REST and SDK examples

```python
# Not run here: needs a live endpoint (from the Databricks docs)
import mlflow.deployments
client = mlflow.deployments.get_deploy_client("databricks")
response = client.predict(
    endpoint="test-model-endpoint",
    inputs={"dataframe_split": {
        "index": [0, 1],
        "columns": ["sepal length (cm)", "sepal width (cm)", "petal length (cm)", "petal width (cm)"],
        "data": [[5.1, 3.5, 1.4, 0.2], [4.9, 3.0, 1.4, 0.2]]}})
```

- **dataframe_split** - the recommended JSON input format for tabular models, a pandas DataFrame in split orientation with `columns` and `data`.
- **ai_query** - a Databricks SQL function that calls a Model Serving endpoint from a query, used for batch scoring and in pipelines.

## Splitting data between endpoints

"Split data between endpoints for real-time inference" is the A/B-test or canary pattern. In Databricks you do not need two endpoints for it: one endpoint can serve several models, and `traffic_config` routes a percentage of requests to each served entity. The docs example gives 90 percent to a model named `current` and 10 percent to a `challenger`:

**[📖 Serve multiple models to a Model Serving endpoint](https://docs.databricks.com/aws/en/machine-learning/model-serving/serve-multiple-models-to-serving-endpoint)** - Traffic split between served entities

```json
"traffic_config": {
  "routes": [
    { "served_model_name": "current", "traffic_percentage": "90" },
    { "served_model_name": "challenger", "traffic_percentage": "10" }
  ]
}
```

Rules from the same page: you cannot serve different model types on one endpoint (a custom model and an external model cannot share it); you change the split later by sending a `PUT` to `/api/2.0/serving-endpoints/{name}/config` with the new `traffic_config` (or in the UI); and querying a served model directly through its own `/served-models/{name}/invocations` URL ignores the traffic settings. This connects to Section 1: the model with the `challenger` alias is a natural candidate for the small slice of traffic, and once it proves itself you promote it to `champion`.

- **traffic_config** - the endpoint setting that lists routes, each pairing a served model name with a traffic percentage.
- **Traffic split** - sending a chosen share of requests to each model behind one endpoint, used for A/B tests and gradual rollouts.

## Detecting drift with data profiling

New objective: "Detect various drift types using Databricks Data profiling." Data profiling is the Unity Catalog feature that was called Lakehouse Monitoring (the old Lakehouse Monitoring docs URL redirects to the data profiling page, checked 2026-12-19); the docs now call it data profiling, under data quality monitoring (the older `quality_monitors` API is marked deprecated in favor of a `data_quality` API). You attach a *profile* to a Unity Catalog table, and on each refresh it computes statistics over time windows and writes them to two Delta metric tables plus an auto-generated dashboard.

**[📖 Data profiling](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/data-profiling/)** - Profile types, baseline tables and metric tables (page dated Sep 11, 2026; read 2026-12-19)

**Where the data comes from.** To watch a model, you profile an *inference table*: a table where each row is a request, with a timestamp, the model inputs, the prediction, and optionally the ground-truth label (which often arrives later and is joined in). Model Serving can log requests and responses to an inference table for you; the current docs describe this as an AI Gateway feature (named "Unity Gateway" on the page read 2026-12-19) that is billed per logged request and can take up to an hour to show the first rows. A batch job can just write its own predictions table.

**Three profile types:**

| Profile type | Use it for | What it computes |
|---|---|---|
| Time series | A table with a timestamp column | Metrics per time window |
| Inference | A model's request log: timestamp, inputs, prediction, model ID, optional label | Data quality plus model performance per window and per model version |
| Snapshot | Any other table | Metrics over the whole table on every refresh (4 TB maximum) |

An inference profile needs the problem type (classification or regression), the prediction column, the timestamp column, the model ID column and the granularities (5 minutes to 1 year), and optionally the label column.

**The two drift types Databricks computes.** The drift metrics table has a `drift_type` column with one of two values:

- **Consecutive drift** compares a window to the previous window (this week against last week).
- **Baseline drift** compares a window to a *baseline table* you supply. For an inference profile the docs suggest the model's training or validation data as the baseline, "so users can be alerted when the data has drifted relative to what the model was trained and validated on".

**What drifts.** In general ML terms (not Databricks' column names), three things can shift, and an inference profile can see all three: the *inputs* (feature or data drift, visible in the drift statistics on each feature column), the *predictions* (prediction drift, the same statistics on the prediction column), and the *relationship between inputs and outcome* (concept drift, which shows up as falling model quality metrics such as accuracy once labels arrive). Data quality changes such as a rising null fraction appear as deltas in the same table.

**The statistics.** For each column the drift table reports deltas (`count_delta`, `avg_delta`, `percent_null_delta` and others) and distribution tests that depend on the column type:

| Column type | Drift statistics in the drift metrics table |
|---|---|
| Numeric | KS test, Wasserstein distance, population stability index (PSI) |
| Categorical | Chi-square test, total variation distance, L-infinity distance, Jensen-Shannon distance |

The docs give PSI thresholds: below 0.1 no significant change, below 0.2 moderate, 0.2 or more significant. I computed the numeric statistics locally with SciPy on 5,000 normal values (mean 50, standard deviation 10) against a fresh sample from the same distribution, and against one whose mean moved to 56:

```
no shift KS stat 0.026 p 0.075 Wasserstein 0.37 PSI 0.005
mean +6 KS stat 0.242 p 4.6e-129 Wasserstein 6.14 PSI 0.361
```

The shifted sample is clear on every measure: the KS p-value is tiny, the Wasserstein distance is about the size of the shift (6.14 against a true 6), and PSI of 0.361 is above the 0.2 "significant" line. The no-shift sample stays under every threshold. (This is my own PSI code with 10 quantile bins, not Databricks' implementation, so exact numbers will differ on the platform.)

Metric tables are ordinary Delta tables, so you query them with SQL, put them on a dashboard, and set SQL alerts on them, for example when PSI on a key feature passes 0.2. The MLOps workflow docs describe exactly that: monitoring writes to production tables, an alert notifies data scientists, and they decide whether to retrain.

**[📖 Data profiling metric tables](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/data-profiling/monitor-output)** - Profile and drift metric table schemas, drift types and PSI thresholds

```python
# Not run here: needs Unity Catalog (from the Databricks "create a profile using the API" page, databricks-sdk >= 0.68.0)
from databricks.sdk import WorkspaceClient
from databricks.sdk.service.dataquality import (Monitor, DataProfilingConfig, InferenceLogConfig,
    InferenceProblemType, AggregationGranularity)
w = WorkspaceClient()
config = DataProfilingConfig(
    output_schema_id=schema.schema_id,
    assets_dir=f"/Workspace/Users/{username}/databricks_quality_monitoring/{TABLE_NAME}",
    inference_log=InferenceLogConfig(
        problem_type=InferenceProblemType.INFERENCE_PROBLEM_TYPE_CLASSIFICATION,
        prediction_column="preds", model_id_column="model_ver",
        label_column="label", timestamp_column="ts",
        granularities=[AggregationGranularity.AGGREGATION_GRANULARITY_1_DAY]))
w.data_quality.create_monitor(monitor=Monitor(object_type="table", object_id=table.table_id,
                                              data_profiling_config=config))
```

Requirements: Unity Catalog, access to Databricks SQL, and `USE CATALOG`, `USE SCHEMA`, `SELECT` on the table plus `MANAGE` on the catalog, schema or table. Profiling runs on serverless compute. Time series and inference profiles only compute metrics over the last 30 days.

- **Data profiling** - the Unity Catalog feature (formerly Lakehouse Monitoring) that computes statistics and drift for a table over time into two metric tables and a dashboard.
- **Inference table** - a table of model requests: timestamp, inputs, prediction, model ID and optional label; profiled with an inference profile to watch a model.
- **Consecutive drift** - drift measured between a time window and the previous window.
- **Baseline drift** - drift measured between a time window and a baseline table, such as the training data.
- **Population stability index (PSI)** - a numeric drift measure; the docs read under 0.1 as no significant change and 0.2 or more as significant.
- **Concept drift** - a change in the relationship between inputs and the outcome, seen as falling model quality even when inputs look stable (general ML term).

## Creating a custom metric

New objective: "Create a custom metric to support a given ML modeling need." The built-in statistics cover generic quality and drift; a custom metric adds a business-specific one, such as an error rate that weights critical customers more. You define it as a SQL expression (a Jinja template) and add it to the profile.

**[📖 Use custom metrics with data profiling](https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-quality-monitoring/data-profiling/custom-metrics)** - Types, parameters and examples, read 2026-12-19

There are three types, and choosing the right one is the likely exam question:

| Type | Computed from | Stored in |
|---|---|---|
| Aggregate | Columns of the primary table, for example `avg(...)` | Profile metrics table |
| Derived | Earlier aggregate metrics only, no table scan, for example `sqrt(squared_avg)` | Profile metrics table |
| Drift | An aggregate or derived metric in two windows, or a window against the baseline | Drift metrics table |

The docs recommend derived and drift metrics where possible, because only aggregate metrics read the primary table. Each metric has a `type`, a `name` (its column in the metric table), `input_columns` (use `[":table"]` when the expression uses several columns), a `definition` and an `output_data_type`. The definition is a single SQL expression with no joins or subqueries, and can use the template parameters `{{input_column}}`, `{{prediction_col}}`, `{{label_col}}`, and for drift `{{current_df}}` and `{{base_df}}`. The docs' model-quality example:

```python
# Not run here: needs Unity Catalog (from the Databricks custom metrics page)
from databricks.sdk.service.catalog import MonitorMetric, MonitorMetricType
from pyspark.sql import types as T

weighted_error = MonitorMetric(
    type=MonitorMetricType.CUSTOM_METRIC_TYPE_AGGREGATE,
    name="weighted_error",
    input_columns=[":table"],
    definition="""avg(CASE
      WHEN {{prediction_col}} = {{label_col}} THEN 0
      WHEN {{prediction_col}} != {{label_col}} AND critical=TRUE THEN 2
      ELSE 1 END)""",
    output_data_type=T.StructField("output", T.DoubleType()).json())

error_rate_delta = MonitorMetric(
    type=MonitorMetricType.CUSTOM_METRIC_TYPE_DRIFT,
    name="error_rate_delta",
    input_columns=[":table"],
    definition="{{current_df}}.weighted_error - {{base_df}}.weighted_error",
    output_data_type=T.StructField("output", T.DoubleType()).json())
```

The first is an aggregate because it reads raw prediction and label columns; the second is a drift metric on top of it. (The custom metrics page still imports `MonitorMetric` from `databricks.sdk.service.catalog`, the older API's module; I have not checked how the new `data_quality` API spells it.)

- **Custom metric** - a user-defined SQL expression added to a data profile, of type aggregate, derived or drift.
- **Aggregate metric** - a custom metric computed from the primary table's columns.
- **Derived metric** - a custom metric computed only from earlier aggregate metrics, with no table scan.
- **Drift metric (custom)** - a custom metric comparing a metric between two windows, or against the baseline, using `{{current_df}}` and `{{base_df}}`.

## Deploy code or deploy model

New objective: "Choose a deploy code or deploy model approach based on model size, training cost, and organizational complexity." This is the Section 1 promotion question seen from the deployment side.

**[📖 Model deployment patterns](https://docs.databricks.com/aws/en/machine-learning/mlops/deployment-patterns)** - Deploy code (recommended) and deploy models, read 2026-12-19

**Deploy code (recommended "in most situations").** The training code moves from development to staging to production, and the model is trained again in each environment, on the full production data in production. Advantages from the docs: the model can be trained on production data where access to it is restricted; automated retraining is safer because the training code is reviewed and tested; and supporting code (features, inference, monitoring) follows the same path. Disadvantages: a steeper hand-off for data scientists, and they need visibility into production training results.

**Deploy models.** The model artifact is trained once in development, tested in staging, and the artifact itself is moved to production. The docs say to consider it when "model training is very expensive or hard to reproduce", when "all work is done in a single Databricks workspace", or when you are "not working with external repos or a CI/CD process". Advantages: a simpler hand-off, and an expensive model is trained only once. Disadvantages: it may not work if production data is not reachable from development; automated retraining is tricky; and supporting code must be deployed to production separately.

Map the guide's three factors onto that:

| Factor | Points to deploy code | Points to deploy model |
|---|---|---|
| Model size and training cost | Cheap, frequent retraining (the docs' example: a fraud model retrained weekly) | Large, expensive, rarely retrained (the docs' example: a big deep neural network for documents) |
| Organizational complexity | Separate dev, staging and prod workspaces, CI/CD, restricted production data | A single workspace, no CI/CD, a small team |

The docs also describe a hybrid: deploy code to staging, train there on full production data, then deploy the model to production. In Unity Catalog an environment usually maps to a catalog, so deploying a model means copying the model version into the production catalog and pointing the alias at it.

- **Deploy code** - promoting the training code through environments and retraining in each, the Databricks default.
- **Deploy model** - promoting a trained model artifact through environments, suited to expensive or hard-to-reproduce training and simple setups.

## Check yourself against the objectives

State the one-line rule for choosing batch, real time or streaming; show where pandas scoring stops and `spark_udf` begins; write the three steps for scoring with an MLflow model in a Lakeflow pipeline; list the ways to create and to query a custom model endpoint; write the shape of a 90/10 traffic split; name the two drift types data profiling computes and the statistics for numeric and categorical columns; pick aggregate, derived or drift for a custom metric; and choose deploy code or deploy model from model size, training cost and team setup. Questions for this section are in the [Databricks ML Associate bank](../../../practice-questions/databricks-ml-associate.md).
