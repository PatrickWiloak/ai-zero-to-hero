# Testing, Asset Bundles, Real-Time Features and Sliced Monitoring

**Last reviewed:** 2026-12-26

This page covers the objectives that notes 01 to 05 leave out: unit and integration tests for ML code, declaring ML assets in a bundle, features computed at request time or from a stream, and monitoring by slice. Test, streaming, model and slicing outputs are real (PySpark 4.3.0, scikit-learn 1.10.0, MLflow 3.19.0, run locally). Code that needs a Databricks workspace is marked not run; its names were checked against the published packages (`databricks-sdk` 0.180.0 and `databricks-feature-engineering` 0.21.0).

## Unit tests for notebook functions

A unit test checks one function with a small, known input. The step that makes it possible is moving logic out of notebook cells into functions that take a DataFrame and return one.

```python
# churn/features.py
def add_spend_ratio(df: DataFrame) -> DataFrame:
    """spend_30d / spend_90d; 0 when there was no spend in 90 days."""
    return df.withColumn("spend_ratio",
        F.when(F.col("spend_90d") > 0, F.col("spend_30d") / F.col("spend_90d"))
         .otherwise(F.lit(0.0)))
```

```python
# tests/test_features.py
from pyspark.testing import assertDataFrameEqual

def test_ratio(spark):
    out = add_spend_ratio(spark.createDataFrame([(1, 30.0, 60.0)], SCHEMA))
    want = spark.createDataFrame([(1, 30.0, 60.0, 0.5)], SCHEMA + ", spend_ratio double")
    assertDataFrameEqual(out, want)

def test_no_spend_gives_zero_not_null(spark):
    out = add_spend_ratio(spark.createDataFrame([(2, 0.0, 0.0)], SCHEMA))
    assert out.first()["spend_ratio"] == 0.0
```

`spark` is a pytest fixture that creates one session for the whole run. All tests passed. Then I removed the `F.when` guard to see whether the tests would notice:

```
[DIVIDE_BY_ZERO] Division by zero. Use `try_divide` to tolerate divisor being 0 and return NULL instead.
1 failed, 2 passed
```

The edge-case test caught it. Spark 4 raises an error here because ANSI mode is on by default; older versions returned null without complaint, which is worse for a feature table.

Test what tends to break: nulls, zeros, empty input, duplicate keys and a missing column. Do not test that Spark can add numbers.

- **Unit test** - a fast test of one function with a small known input and an expected output.
- **assertDataFrameEqual** - the PySpark testing function that compares two DataFrames' schemas and rows and shows the differences.
- **pytest fixture** - a reusable setup function, such as one shared Spark session for all tests.

## Where functions and tests can live

[Databricks' testing guide](https://docs.databricks.com/aws/en/notebooks/testing) compares three layouts, and this objective follows it closely:

| Approach | Benefits | Challenges |
|---|---|---|
| Functions and tests outside notebooks, in files | Functions can be called from notebooks and from other code; test frameworks work better; tests are easy to discover and run | Not supported for Scala notebooks; more files to track |
| Functions in one notebook, tests in another | Functions are easier to reuse across notebooks | More notebooks to track; functions cannot be used outside notebooks and are harder to test there |
| Functions and tests in the same notebook | One place to track everything | Functions are harder to reuse, and cannot be used outside that notebook |

Databricks recommends the first layout for Python and R, and the second for Scala. For SQL it suggests SQL user-defined functions stored in a schema, called and tested from any notebook.

For anything headed to production in Python, use files. The notebook then becomes a thin layer that calls tested functions.

## Integration tests for the whole pipeline

An integration test checks that the parts work together: features, training, evaluation, deployment and inference. It uses a small dataset and asserts on structure and sanity, not on exact accuracy.

```python
def test_features_train_gate_save_load_score(spark, tmp_path):
    raw = make_raw(spark)                                  # 400 synthetic customers
    model, auc = pipeline.train(raw)                       # features, training, evaluation
    assert pipeline.passes_gate(auc)                       # quality gate
    model.write().overwrite().save(str(tmp_path / "m"))    # stands in for deployment
    preds = pipeline.score(PipelineModel.load(str(tmp_path / "m")),
                           raw.drop("churned"))            # inference, without the label
    assert preds.count() == raw.count()
    assert {r[0] for r in preds.select("prediction").distinct().collect()} <= {0.0, 1.0}
```

This passed, taking 9.4 seconds against about 2 seconds for a unit test. Dropping the label before scoring is deliberate: it proves that inference does not depend on a column that will not exist in production.

On Databricks the same test runs as a job in a staging workspace, against a staging catalog. Each stage should have its own check:

| Stage | What to assert |
|---|---|
| Feature engineering | Expected columns, unique keys, no unexpected nulls |
| Training | A run was logged and a model version registered |
| Evaluation | The metric beats a floor and the current champion |
| Deployment | The endpoint is ready and serves the expected version |
| Inference | One prediction per input row, in a valid range |

Databricks' MLOps Stacks template follows this order: opening a pull request triggers unit tests and integration tests in an isolated staging workspace, and production jobs run from a release branch.

- **Integration test** - a test that runs the pipeline's stages together, from features to inference, on a small dataset in a staging environment.
- **Quality gate** - a rule a new model must pass before promotion, such as beating both a minimum score and the current champion.

**[📖 MLOps Stacks](https://github.com/databricks/mlops-stacks)** - Template with training, validation and deployment jobs plus CI/CD

## Declaring ML assets in a bundle

The exam guide says Databricks Asset Bundles (DABs). Databricks has since renamed them Declarative Automation Bundles, with the same initials and no change to the configuration. A bundle describes your jobs and ML assets in YAML, so every environment is created from the same reviewed file.

```yaml
bundle:
  name: churn
variables:
  catalog:
    description: Unity Catalog catalog for this environment
resources:
  experiments:
    churn:
      name: /Shared/${bundle.target}-churn
  registered_models:
    churn:
      name: churn
      catalog_name: ${var.catalog}
      schema_name: ml
      grants:
        - principal: account users
          privileges: [EXECUTE]
  model_serving_endpoints:
    churn:
      name: ${bundle.target}-churn
      config:
        served_entities:
          - name: current
            entity_name: ${var.catalog}.ml.churn
            entity_version: "3"
            workload_size: Small
            scale_to_zero_enabled: true
        traffic_config:
          routes:
            - served_model_name: current
              traffic_percentage: 100
targets:
  dev:
    mode: development
    default: true
    variables:
      catalog: dev
  prod:
    mode: production
    variables:
      catalog: prod
```

I checked this file against the bundle schema in the Databricks CLI repository, and it is valid. It has not been deployed. The schema catches a misspelled field, but it accepted the file with `schema_name` removed, so run `databricks bundle validate` too.

Know these three resource names: `experiments`, `registered_models` and `model_serving_endpoints`. The bundle creates the registered model, which is the container. A training job creates the versions inside it. That causes an ordering problem on a first deployment: an endpoint cannot serve version 3 before a job has produced it.

```bash
databricks bundle validate -t dev
databricks bundle deploy -t dev
databricks bundle run retrain -t dev     # needs a job named "retrain" under resources.jobs
```

- **Asset bundle** - YAML that declares Databricks jobs and ML assets as code so each environment is deployed from the same definition; now named Declarative Automation Bundles.
- **Bundle target** - a named environment in a bundle, such as dev or prod, with its own workspace, mode and variable values.

## Features at request time

Some features can only be computed when the request arrives, such as how a purchase compares with the customer's average. There are two ways to do it.

**Inside the model.** A custom MLflow model computes the feature in `predict`:

```python
class FraudModel(mlflow.pyfunc.PythonModel):
    def load_context(self, context):
        self.clf = joblib.load(context.artifacts["clf"])      # once, at start-up

    def predict(self, context, model_input, params=None):
        feats = pd.DataFrame({"ratio": model_input["amount"]
                                       / model_input["avg_30d"].clip(lower=1)})
        return self.clf.predict_proba(feats)[:, 1].round(3)
```

Saved, loaded back and called with two requests, a 40 purchase against an average of 50 and a 450 purchase against an average of 60:

```
scores [0.0, 1.0]
```

With a signature saved, leaving out `avg_30d` was rejected before `predict` ran (`Failed to enforce schema`). The weakness of this approach is duplication: training code must compute `ratio` in exactly the same way.

**As an on-demand feature (not run).** Write the calculation once as a Unity Catalog Python function, then refer to it with `FeatureFunction`:

```sql
CREATE FUNCTION main.ml.spend_ratio(amount DOUBLE, avg_30d DOUBLE)
RETURNS DOUBLE LANGUAGE PYTHON AS $$ return amount / max(avg_30d, 1.0) $$;
```

```python
features = [
    FeatureLookup(table_name="main.ml.customer_features",
                  feature_names=["avg_30d"], lookup_key="customer_id"),
    FeatureFunction(udf_name="main.ml.spend_ratio", output_name="ratio",
                    input_bindings={"amount": "amount", "avg_30d": "avg_30d"}),
]
training_set = fe.create_training_set(df=labels, feature_lookups=features, label="is_fraud")
```

Log the model with `fe.log_model(..., training_set=training_set)` and the same lookup and function are used in training and serving. That is the point of the objective: one definition, so no training-serving skew.

To serve features without a model, for example to an application outside Databricks, create a feature spec and an endpoint for it:

```python
fe.create_feature_spec(name="main.ml.fraud_features", features=features)
```

The endpoint's served entity uses `entity_name="main.ml.fraud_features"` and leaves the version empty.

- **On-demand feature** - a feature computed when the request arrives, defined once as a Unity Catalog function so training and serving share it.
- **FeatureFunction** - the class that adds a Unity Catalog Python function to a training set or feature spec, mapping its inputs to columns.
- **Feature spec** - a named set of feature lookups and functions in Unity Catalog that can be served from an endpoint.

## Online stores with the SDK

A serving endpoint needs feature lookups in milliseconds, so the offline Delta table is copied to an online store. The exam objective says "online tables". Databricks' current answer is the [Online Feature Store](https://docs.databricks.com/aws/en/machine-learning/feature-store/online-feature-store), built on Lakebase; the old online tables page now redirects there. It works like this (not run):

```python
store = fe.create_online_store(name="fraud-store", capacity="CU_2")

fe.publish_table(online_store=store,
                 source_table_name="main.ml.customer_features",
                 online_table_name="main.ml.customer_features_online",
                 publish_mode="TRIGGERED")
```

Before `publish_table` works, the source table needs a primary key constraint with no null keys, and change data feed for the two modes that need it. Capacity is `CU_1`, `CU_2`, `CU_4` or `CU_8`. Add read replicas for more read traffic, and delete stores you no longer use, because they cost money while they exist.

| Publish mode | Behavior | Needs change data feed | Choose it when |
|---|---|---|---|
| `SNAPSHOT` | Copies the full table each time | No | The table is small or most rows change |
| `TRIGGERED` (default) | Copies changes when you run it | Yes | Hourly or daily freshness is enough |
| `CONTINUOUS` | Streams changes as they arrive | Yes | Features must be seconds or minutes old |

The older API is `OnlineTableSpec`, with `source_table_full_name`, `primary_key_columns` and the matching choices `perform_full_copy`, `run_triggered` and `run_continuously`. Learn the three modes; they are the same idea in both.

- **Publish mode** - how an online table follows its source: snapshot (full copy), triggered (changes on demand) or continuous (changes as they arrive).

## Features from a stream

A streaming feature such as "transactions in the last 10 minutes" needs a window, and a rule for late events. The watermark is that rule: it says how late an event may be and still count.

```python
(events.withWatermark("ts", "10 minutes")
       .groupBy("customer_id", F.window("ts", "10 minutes"))
       .agg(F.count("*").alias("tx"), F.sum("amount").alias("spend")))
```

I sent three files of events, one at a time:

```
1. events at 10:01, 10:04 (customer 1) and 10:06 (customer 2)
     customer 1, window 10:00: tx 2, spend 30
2. a late event at 10:09, and one at 10:35
     customer 1, window 10:00: tx 3, spend 37     <- late, still counted
3. a very late event at 10:02
     late rows dropped: 1                         <- behind the watermark
```

After the 10:35 event the watermark moved to 10:25, so the 10:00 window closed. A longer watermark accepts more late data but keeps more state in memory.

A design that scales has five parts:

1. **Ingest** from a message bus or files into a Delta table, so events can be replayed.
2. **Aggregate** with a window and a watermark. Use the RocksDB state store when there are millions of keys; Spark's documentation recommends it to avoid memory pressure in the JVM.
3. **Write** to a feature table keyed by entity, merging inside `foreachBatch`. Batches can be retried, so the write must be safe to repeat.
4. **Publish** to the online store in continuous mode.
5. **Recover** with one checkpoint location per query. Never share or delete it casually.

Use streaming only if the decision needs it. If the model scores once a day, a batch job is cheaper and easier to run.

- **Watermark** - the limit on how late an event may arrive and still be counted; it also lets Spark discard old state.
- **Checkpoint location** - the storage path where a streaming query records its progress and state so it can restart where it stopped.

## Monitoring by slice and time window

An overall metric can hide a failure in one group. I simulated 28 days of predictions in which one region, 10% of traffic, broke in the last week:

```
accuracy      week 1   week 2   week 3   week 4
overall       0.916    0.924    0.916    0.886
north         0.916    0.925    0.915    0.926
south         0.916    0.924    0.918    0.922
west          0.915    0.923    0.916    0.536
```

Over the whole period accuracy was 0.911, which looks healthy. By week the total slipped 3 points. Only the slice shows that the west model is close to a coin toss.

Data profiling (formerly Lakehouse Monitoring) does this with two settings:

- **`slicing_exprs`**, for example `["region", "amount > 1000"]`. Each expression is applied on its own, not combined: a condition gives a true slice and a false slice, and a column gives one slice per value, up to the 100 most frequent. To see a combination, write it as one expression.
- **`granularities`**, the time windows, from 5 minutes to 1 year. For an inference profile, a slice per model ID is created automatically.

Choose the window from the number of rows in the smallest slice. The west region above had about 700 rows a week but only 4 an hour, so an hourly chart would be noise.

- **Slicing expression** - a column or condition that splits monitoring metrics into groups; each expression is evaluated independently.
- **Granularity** - the length of the time window over which monitoring metrics are aggregated, such as 1 hour or 1 day.

## Check yourself against the objectives

Write a unit test for a function with a zero in the denominator; give one benefit and one challenge for each way of organizing tests; list an assertion for each pipeline stage; name the three ML resource types in a bundle; explain why an on-demand feature avoids skew; choose a publish mode from a freshness requirement; say what happens to an event behind the watermark; and explain why a slice needs enough rows for its window.
