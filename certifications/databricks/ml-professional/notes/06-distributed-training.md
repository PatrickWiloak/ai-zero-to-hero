# Distributed Training: Spark ML, pandas Function APIs and Ray

**Last reviewed:** 2026-12-26

This page covers the scaling objectives in the Model Development section: when Spark ML is the right tool, how to train one model per group with the pandas Function APIs, how to tune with Ray, and how to choose between a bigger machine and more machines. Outputs below are real, from PySpark 4.3.0, scikit-learn 1.10.0 and Ray 2.61.0 on one 4-core machine. They show how the tools behave, not how a Databricks cluster performs. Anything that needs a workspace is marked not run.

## Four ways to spread the work

Most questions in this area are answered by asking what is being split.

| What is split | Tool | Example |
|---|---|---|
| The rows of one model's training data | Spark ML | One logistic regression on a table too big for one machine |
| Many small, independent models | `groupBy().applyInPandas()` | One demand model per store |
| Many trials of one model | Ray Tune, or Optuna on Spark | 200 hyperparameter combinations |
| Prediction over many rows | `mapInPandas`, a pandas UDF, or `spark_udf` | Scoring a billion rows with a scikit-learn model |

## When Spark ML is the right choice

Spark ML trains one model across a cluster. That costs coordination on every pass over the data, so it pays off only when the data is large enough. I fitted logistic regression on the same 10 features with both libraries:

```
rows         scikit-learn fit   Spark ML fit   accuracy (both)
2,000        0.01 s             1.13 s         0.990
1,000,000    0.41 s             5.38 s         0.910

one-row predict:  scikit-learn 0.2 ms    Spark ML about 65 ms
```

On one machine, Spark ML was slower at both sizes and no more accurate. Its advantage is not speed on data that fits in memory. It is that it still works when the data does not fit.

| Choose Spark ML when | Choose a single-node library when |
|---|---|
| Training data does not fit in one machine's memory | It fits, or a sample is good enough |
| Features already come from large Spark tables and joins | Features are small or already aggregated |
| Predictions run in batch or streaming over Spark tables | You need a prediction in milliseconds for one row |
| The algorithm exists in Spark ML (linear models, trees, k-means, ALS) | You need an algorithm Spark ML lacks |

The last-but-one row is a common trap: a `PipelineModel` needs a Spark session to predict, which is why it is a poor fit for low-latency serving.

- **Spark ML** - Spark's machine learning library, which trains one model across a cluster by splitting the rows; best when the training data does not fit on one machine.

## Training one model per group with the pandas Function API

When each store, device or customer segment needs its own model, the models are independent, so the work splits cleanly. `applyInPandas` hands your function each group as a pandas DataFrame, and you return a pandas DataFrame that matches the schema you declare.

```python
def train_store(g: pd.DataFrame) -> pd.DataFrame:
    m = LinearRegression().fit(g[["price"]], g["units"])
    rmse = mean_squared_error(g["units"], m.predict(g[["price"]])) ** 0.5
    return pd.DataFrame([{"store": int(g["store"].iloc[0]), "n": len(g),
                          "slope": float(m.coef_[0]), "rmse": float(rmse),
                          "model": pickle.dumps(m)}])

models = sales.groupBy("store").applyInPandas(
    train_store, "store long, n long, slope double, rmse double, model binary")
```

Run on 20 stores with different price sensitivity:

```
|store|  n|slope|rmse|
|    0|200|-1.05|2.04|
|    1|200|-1.54|2.03|

error (RMSE) with one model per store: 2.02
error (RMSE) with one global model:   16.83
```

The per-store models win here because I built the data so that price sensitivity differs by store. If groups behave alike, or some have only a few rows, one global model with the group as a feature is usually safer.

**Inference per group.** Join each group to its own model with a cogroup:

```python
def score(rows: pd.DataFrame, model_row: pd.DataFrame) -> pd.DataFrame:
    m = pickle.loads(model_row["model"].iloc[0])
    return rows.assign(pred=m.predict(rows[["price"]]))

(sales.groupBy("store").cogroup(models.groupBy("store"))
      .applyInPandas(score, "store long, price double, units double, pred double"))
```

Three things go wrong in practice:

- **Memory.** Spark's documentation says all the data for a group is loaded into memory before the function runs. One very large group can fail the job, and adding workers does not help, because a group is never split.
- **Skew.** The job lasts as long as its slowest group. Ten thousand small stores and one giant one means a long wait for one task.
- **Tracking.** Log to MLflow from inside the function if you need a run per group. For thousands of groups, writing the metrics to a table, as above, is easier to query.

Only load pickled models that your own pipeline wrote. Unpickling a file from elsewhere can run any code it contains.

### Choosing between the pandas APIs

| API | Your function receives | Output rows | Use it for |
|---|---|---|---|
| pandas UDF | A column, in batches | Same number as the input | Adding a prediction column |
| `mapInPandas` | An iterator of DataFrame batches | Any number | Batch scoring where the model loads once per partition |
| `applyInPandas` | One whole group | Any number | Training per group |
| `cogroup().applyInPandas` | Matching groups from two tables | Any number | Scoring each group with its own model |

`mapInPandas` and pandas UDFs work in Arrow batches of 10,000 rows by default (`spark.sql.execution.arrow.maxRecordsPerBatch`). `applyInPandas` ignores that limit, because it must see the whole group.

- **applyInPandas** - a pandas Function API that runs your Python function once per group and loads the whole group into memory; used to train one model per group.
- **mapInPandas** - a pandas Function API that passes your function an iterator of batches, so a model can be loaded once and reused; used for batch inference.
- **Cogrouped map** - applying one function to matching groups from two DataFrames, for example each store's rows and that store's model.

**[📖 Apache Arrow in PySpark](https://spark.apache.org/docs/latest/api/python/tutorial/sql/arrow_pandas.html)** - Grouped map, map and cogrouped map

## Tuning with Ray

Ray runs ordinary Python functions in parallel. Ray Tune builds on it: you write an objective, describe the search space, and it runs the trials.

```python
def objective(cfg):
    for n in (25, 50, 100, 200):                       # train in growing steps
        m = GradientBoostingRegressor(n_estimators=n, max_depth=cfg["max_depth"],
                                      learning_rate=cfg["learning_rate"], random_state=0)
        rmse = -cross_val_score(m, X, y, cv=3, scoring="neg_root_mean_squared_error").mean()
        tune.report({"rmse": rmse, "n_estimators": n})  # lets the scheduler stop bad trials

tuner = tune.Tuner(
    tune.with_resources(objective, {"cpu": 1}),
    param_space={"max_depth": tune.choice([2, 3, 4, 6]),
                 "learning_rate": tune.loguniform(0.01, 0.5)},
    tune_config=tune.TuneConfig(metric="rmse", mode="min", num_samples=20,
                                max_concurrent_trials=4,
                                scheduler=ASHAScheduler(max_t=4, grace_period=1, reduction_factor=2)))
results = tuner.fit()
```

20 trials on 4 cores:

```
at a time   seconds   stopped early
1           50.5      11 of 20
4           16.3      14 of 20
```

Four at a time was about 3 times faster, not 4. The two runs drew different random settings and stopped different trials, so read this as a rough picture. Two ideas matter for the exam:

- **Early stopping.** The ASHA scheduler ends weak trials after a few steps. That only works if the objective reports intermediate results.
- **Concurrency is a trade-off.** A search method that learns from finished trials learns less when many run at once. Random search loses nothing.

**On Databricks (not run).** Ray runs on top of the Spark cluster. The open-source function is `ray.util.spark.setup_ray_cluster`:

```python
from ray.util.spark import setup_ray_cluster, shutdown_ray_cluster
import ray

setup_ray_cluster(min_worker_nodes=2, max_worker_nodes=4,   # different values turn on autoscaling
                  num_cpus_worker_node=8)
ray.init()          # finds the cluster through RAY_ADDRESS
...
shutdown_ray_cluster()
```

Ray starts its head node on the Spark driver and its workers on the Spark workers. Setting `max_worker_nodes` to `MAX_NUM_WORKER_NODES` gives Ray everything the Spark application has, so other Spark work on that cluster would have to wait.

Three limits from [Databricks' Ray page](https://docs.databricks.com/aws/en/machine-learning/ray/) are easy to miss: Ray needs a cluster with dedicated or no-isolation shared access, or a jobs cluster; it is not supported on serverless compute; and running `%pip` while a Ray cluster is up shuts it down, so install libraries first.

- **Ray Tune** - Ray's hyperparameter tuning library; it runs trials in parallel and can stop weak ones early.
- **ASHA scheduler** - an early-stopping method that ends poorly performing trials after a few steps and gives the remaining ones more resources.
- **setup_ray_cluster** - the function in `ray.util.spark` that starts a Ray cluster on a Spark cluster, with the head on the driver and workers on the Spark workers.

## Ray or Spark

| Question | Spark | Ray |
|---|---|---|
| Built around | The same operation over partitions of data | Python tasks and actors that can each do different work |
| Strong at | Joins, aggregation, feature tables, batch scoring | Tuning, reinforcement learning, distributed deep learning, custom Python |
| Weak at | Workloads with uneven or changing tasks | Large SQL-style joins and aggregation |
| Per-group models | `applyInPandas`, simple when the data is already in Spark | Possible, useful when groups need different resources |

They are often used together: Spark prepares the features, Ray tunes or trains, and Spark scores the results. If a scenario is mostly about data, choose Spark. If it is mostly about many Python computations, choose Ray. Databricks puts it in two terms: Spark is **data parallelism** (one operation over many partitions) and Ray is **task parallelism** (many different computations at once).

To combine them, keep heavy data preparation in its own job task so the two do not compete for memory, and hand the result over with `ray.data.from_spark`.

**[📖 When to use Spark or Ray](https://docs.databricks.com/aws/en/machine-learning/ray/spark-ray-overview)** - Databricks' own comparison

## A bigger machine or more machines

**Vertical scaling** means a larger node. **Horizontal scaling** means more nodes.

| Situation | Better first move | Why |
|---|---|---|
| scikit-learn or XGBoost on one node runs out of memory | Vertical | The library uses one machine, so extra workers sit idle |
| One oversized group in `applyInPandas` | Vertical, or split the group | A group is never divided |
| Many independent trials or groups | Horizontal | The work splits with little communication |
| Spark ML on data larger than any one node | Horizontal | Rows are spread across executors |
| Deep learning that fits on one node | Vertical (more GPUs in that node) | GPUs in one node communicate faster than across a network |
| Deep learning that does not fit on one node | Horizontal | There is no other choice |

Vertical scaling is simpler and needs no code change, but it stops at the largest instance and leaves one point of failure. Horizontal scaling goes further, but the gain shrinks as communication and uneven tasks add up. The quickest test is to ask whether the current workers are busy. If one is at 100% and the rest are idle, more workers will not help.

- **Vertical scaling** - moving to a larger node with more memory, cores or GPUs; the right first step when the library only uses one machine.
- **Horizontal scaling** - adding nodes; the right step when the work divides into independent parts or the data exceeds one node.

## Check yourself against the objectives

Say what is being split in a scenario and name the tool; give two reasons not to use Spark ML; write an `applyInPandas` call with its schema; explain why adding workers does not fix one oversized group; say what early stopping needs from the objective; name where the Ray head and workers run; and pick vertical or horizontal scaling from a description of which nodes are busy.
