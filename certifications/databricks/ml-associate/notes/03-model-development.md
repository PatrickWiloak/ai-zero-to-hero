# Section 3: Model Development (31%)

**Last reviewed:** 2026-12-19

This section is the classic machine learning core: choose an algorithm, build a training pipeline, tune it, validate it, score it with the right metric, diagnose bias and variance, and explain the result. It follows the [official exam guide (December 2026)](https://www.databricks.com/sites/default/files/2026-11/Databricks-Certified-Machine-Learning-Associate-Transition-Exam-Guide-Dec-9-2026.pdf), live from December 9, 2026. Outputs below are real: scikit-learn 1.9.1 and PySpark 4.3.0 (local mode) for the older examples, and scikit-learn 1.10.0, Optuna 5.1.0 and SHAP 0.54.1 for the tuning, SHAP and feature-selection runs, all in throwaway environments outside the repo. Anything that needs a Databricks workspace is marked not run.

**Changed 2026-12-09.** Hyperopt is gone from the outline: the objective "Use Hyperopt's fmin operation" is replaced by "Use Optuna to perform distributed hyperparameter tuning". Four objectives are new: whether ML is the right approach at all, deep learning versus traditional ML, SHAP explanations, and feature selection with importance scores. The weight stays at 31%. Older study material that teaches `fmin` and `SparkTrials` is for the retired exam; Databricks' docs say open-source Hyperopt "is no longer being maintained" and is not in Databricks Runtime ML after 16.4 LTS ML.

**[📖 Hyperparameter tuning on Databricks](https://docs.databricks.com/aws/en/machine-learning/automl-hyperparam-tuning/)** - Optuna, Ray Tune and the Hyperopt deprecation note (page dated Sep 11, 2026; read 2026-12-19)

## Choosing an algorithm for a scenario

"Use ML foundations to select the appropriate algorithm" means reading the problem: what is the target, how much data, do you need to explain it, and how large is the data.

| If the scenario says | Think | Typical choices |
|---|---|---|
| Predict a number | Regression | Linear regression (baseline, interpretable), random forest or gradient-boosted trees (non-linear) |
| Predict one of several labels | Classification | Logistic regression, random forest, gradient-boosted trees |
| No labels, find groups | Clustering | k-means |
| Predict a value over time, with seasonality | Forecasting | Prophet, ARIMA |
| Must explain to a regulator | Interpretability first | Linear or logistic regression, a shallow decision tree |
| Tabular data, want strong accuracy | Ensembles of trees | Random forest, XGBoost, LightGBM |

The table is general practice; the Spark ML docs and the Databricks AutoML docs list these same families (AutoML classification uses decision trees, random forests, logistic regression, XGBoost and LightGBM). The reasoning step the exam rewards is to match the *target type* first and the *constraint* second.

## Mitigating data imbalance

Imbalance means one class dominates (churners are 10 percent of customers). A model can look excellent by predicting the majority every time. I built a dataset with an 11 percent minority class and trained logistic regression with and without `class_weight="balanced"`:

```
minority share 0.110
class_weight None recall 0.25 precision 0.62 F1 0.36 AUC 0.838 logloss 0.257 acc 0.901
class_weight balanced recall 0.77 precision 0.28 F1 0.41 AUC 0.839 logloss 0.499 acc 0.755
always-majority accuracy 0.890
```

Read that table slowly. Plain accuracy of 0.901 barely beats the 0.890 you get by always predicting the majority, while recall on the minority is only 0.25. The cost-sensitive version raises recall to 0.77, and accuracy falls to 0.755, because it now makes more false alarms (precision 0.28). The AUC is almost unchanged, which tells you the ranking ability is the same and what changed is where the decision threshold sits. Log loss got worse because the class weights distort the probabilities. So: accuracy is the wrong metric for imbalance, and the right fix is chosen by what mistakes cost.

Methods the exam expects you to name:

- **Cost-sensitive learning**: give the minority class a higher misclassification weight (`class_weight` in scikit-learn, a weight column in Spark ML). This is the direct answer to "mitigate the bias toward the majority" in the guide's sample question.
- **Resampling**: oversample the minority class (including synthetic samples such as SMOTE) or undersample the majority.
- **Better metrics and thresholds**: judge by precision, recall, F1 or area under the precision-recall curve, and move the threshold.
- **Stratified splits**: keep the class ratio in every training and validation split.

Feature scaling, a simpler model, or more majority-class rows do not address imbalance.

- **Class imbalance** - a training set where one class is far more common than another, so a model can score high accuracy while missing the minority class.
- **Cost-sensitive learning** - training with a higher penalty for misclassifying the minority class, so the model stops favoring the majority.
- **Stratified split** - a train/validation split that preserves the class proportions in every part.

## Estimators and transformers; building a training pipeline

Spark ML draws one clean line. A **Transformer** "can transform one DataFrame into another DataFrame", through a `transform()` method that generally appends columns. An **Estimator** "can be fit on a DataFrame to produce a Transformer", through `fit()`, which returns a `Model` that is itself a Transformer. A **Pipeline** chains stages (Transformers and Estimators) in order, and "A Pipeline is an Estimator": `fit()` produces a `PipelineModel`, which is a Transformer in which every Estimator has become a fitted Transformer.

**[📖 ML Pipelines](https://spark.apache.org/docs/latest/ml-pipeline.html)** - Definitions of Transformer, Estimator, Pipeline and PipelineModel

Run on my small dataset (median imputer, string indexer, one-hot encoder, vector assembler, logistic regression):

```
pipeline type: Pipeline fit -> PipelineModel ; stages: ['ImputerModel', 'StringIndexerModel', 'OneHotEncoderModel', 'VectorAssembler', 'LogisticRegressionModel']
```

`Imputer`, `StringIndexer`, `OneHotEncoder` and `LogisticRegression` are estimators that became `...Model` transformers on `fit`; `VectorAssembler` is a plain Transformer and stays as is. The pipeline's real value is that the same learned imputation and encoding are applied to training and to new data, with no hand-copied steps, and the fitted pipeline is what you log and register.

```python
# Spark ML training pipeline (run locally on PySpark 4.3.0 for this guide)
pipe = Pipeline(stages=[imp, idx, oh, va, lr])
model = pipe.fit(train_df)        # PipelineModel
preds = model.transform(test_df)
```

- **Transformer** - a Spark ML component with a `transform()` method that turns one DataFrame into another, usually by adding columns.
- **Estimator** - a Spark ML component with a `fit()` method that learns from a DataFrame and returns a Model, which is a Transformer.
- **Pipeline** - an ordered chain of transformers and estimators that is itself an estimator; fitting it returns a PipelineModel.

## Hyperparameter tuning with Optuna: random, grid and Bayesian search

A hyperparameter is a setting you choose before training (tree depth, regularization strength). Tuning is a search over them, and the search strategies differ in cost:

- **Grid search** tries every combination of the values you list. Thorough, but the cost multiplies with each added hyperparameter.
- **Random search** samples combinations at random from ranges you set. It often finds good settings with far fewer trials, especially when only a few hyperparameters matter.
- **Bayesian search** uses the results of earlier trials to decide the next one. Optuna's default sampler, TPE (Tree-structured Parzen Estimator), works this way.

### Optuna's pieces: study, trial, objective, sampler, pruner

Optuna has four ideas, and the guide's sample question tests the second.

1. **Objective function.** A Python function that takes a `trial`, builds and trains a model, and returns the number to optimize (a validation error to minimize, or a score to maximize).
2. **The search space is defined inside the objective,** by calling `trial.suggest_*` methods: `suggest_float(name, low, high, log=...)` for continuous values, `suggest_int(name, low, high)` for integers, and `suggest_categorical(name, choices)` for a set of named options such as which model to use. Because the space is built while the function runs, it can branch: an SVR trial asks for `C`, a random forest trial asks for `max_depth`. Databricks calls this a "dynamic search space".
3. **Study.** `optuna.create_study(direction="minimize")` holds all the trials; `study.optimize(objective, n_trials=...)` runs them; `study.best_params` and `study.best_value` give the winner.
4. **Sampler and pruner.** The sampler picks the next hyperparameters (`TPESampler` is the default, `RandomSampler` is random search, `GridSampler` is grid search). A pruner stops an unpromising trial early, based on intermediate values the objective reports with `trial.report` and checks with `trial.should_prune()`. Databricks' docs list `MedianPruner` as the default pruner for its Spark study class.

```python
# Run locally (Optuna 5.1.0, scikit-learn 1.10.0, the scikit-learn diabetes dataset)
def objective(trial):
    name = trial.suggest_categorical("regressor", ["SVR", "RandomForestRegressor"])
    if name == "SVR":
        m = SVR(C=trial.suggest_float("svr_c", 1e-2, 1e3, log=True))
    else:
        m = RandomForestRegressor(max_depth=trial.suggest_int("rf_max_depth", 2, 16),
                                  n_estimators=50, random_state=0)
    m.fit(X_train, y_train)
    return mean_squared_error(y_val, m.predict(X_val)) ** 0.5   # RMSE, minimized

study = optuna.create_study(direction="minimize", sampler=optuna.samplers.TPESampler(seed=0))
study.optimize(objective, n_trials=30)
```

```
TPE best RMSE 56.0 {'regressor': 'SVR', 'svr_c': 6.776} trials 30 {'SVR': 19, 'RandomForestRegressor': 11}
Random best RMSE 56.6 {'regressor': 'SVR', 'svr_c': 12.251} trials 30 {'SVR': 15, 'RandomForestRegressor': 15}
Grid trials run: 4 best {'regressor': 'RandomForestRegressor', 'rf_max_depth': 4}
pruner: complete 16 pruned 4
```

Read the first two lines together. With the same 30-trial budget, TPE spent 19 trials on SVR once SVR started winning, while random search split its trials evenly; TPE ended slightly better (56.0 against 56.6). That is what "uses earlier results" looks like, but on a small problem the gap is small, so do not read this as proof that TPE always wins. The grid line shows `GridSampler` running exactly the four listed depths. The last line is a separate 20-trial study with `MedianPruner`: 4 trials were stopped early because their intermediate RMSE was worse than the median of earlier trials at the same step.

The guide's sample question is about the first line of the objective: to let Optuna choose between model types, use `trial.suggest_categorical('regressor', ['SVR', 'RandomForestRegressor'])`. `suggest_float` and `suggest_uniform` need numeric bounds, and `suggest_int(..., 0, 1)` returns 0 or 1, not a model name.

**[📖 Optuna documentation](https://optuna.readthedocs.io/en/stable/)** - Study, Trial, samplers and pruners

### Distributed tuning on Databricks, and parallelizing single-node models

The objectives "Parallelize single node models for hyperparameter tuning" and "Use Optuna to perform distributed hyperparameter tuning" are the same job seen from two sides: each trial trains one small, single-machine model (scikit-learn, for example), and many trials run at once on different machines.

Databricks documents this pattern on its Optuna page (dated Nov 2, 2026; read 2026-12-19). MLflow 3 adds two classes:

- **`MlflowStorage`** (`mlflow.optuna.storage`) lets Optuna use the MLflow Tracking Server as its storage backend, so all workers share one record of the study. It batches writes to avoid REST API throttling.
- **`MlflowSparkStudy`** (`mlflow.pyspark.optuna.study`) "enables launching parallel Optuna studies using PySpark executors". It wraps an Optuna study, and takes a study name, the storage, and optional `sampler` (default `TPESampler`) and `pruner` (default `MedianPruner`).

The docs say MLflow 3 is pre-installed in Databricks Runtime 17.1 ML and above; on older runtimes you `%pip install` MLflow and Optuna.

```python
# Not run here: needs a Databricks cluster (adapted from the Databricks Optuna page)
import mlflow
from mlflow.optuna.storage import MlflowStorage
from mlflow.pyspark.optuna.study import MlflowSparkStudy

mlflow_storage = MlflowStorage(experiment_id=experiment_id)
mlflow_study = MlflowSparkStudy(study_name="spark-mlflow-tuning", storage=mlflow_storage)
mlflow_study.optimize(objective, n_trials=8, n_jobs=4)
best_params = mlflow_study.best_params
```

(The docs example ends with `best_params = study.best_params`, which names a variable it never created; the line above uses the study object it did create. I have not run either on Databricks.)

The Databricks tuning overview also says Optuna "can be easily parallelized with Joblib", and names Ray Tune as the other recommended option. Locally, `study.optimize(objective, n_trials=16, n_jobs=4)` runs four trials at a time in threads on one machine (in my run: 16 trials, best RMSE 56.2); that is parallel but not distributed.

The trade-off from the Hyperopt days still holds, because it is about any adaptive search: running more trials at once finishes sooner, but each new trial has seen fewer finished results, so a Bayesian sampler has less to learn from. The split of work also matters: distribute the *trials* when each model is single-node. When the model itself already trains across the cluster (Spark MLlib), the old Hyperopt docs said to run trials without Spark-level parallelism and let the training use the cluster; the Databricks Optuna page does not discuss that case, so treat it as reasoning carried over, not a documented Optuna rule.

**MLflow logging.** With `MlflowStorage`, the study's trials are recorded in an MLflow experiment. Without it, a common pattern is to open a parent run around `study.optimize` and log each trial's parameters and metric inside the objective, as a nested run (`mlflow.start_run(nested=True)`); the [MLflow note on runs](01-databricks-machine-learning.md) covers the logging calls.

**[📖 Hyperparameter tuning with Optuna](https://docs.databricks.com/aws/en/machine-learning/automl-hyperparam-tuning/optuna)** - MlflowStorage, MlflowSparkStudy and a notebook example

- **Optuna** - an open-source hyperparameter tuning library in which the search space is defined inside the objective function through `trial.suggest_*` calls; the Databricks-recommended replacement for Hyperopt.
- **Study** - the Optuna object that runs and stores all trials (`create_study`, `optimize`, `best_params`).
- **Trial** - one evaluation of the objective; it suggests hyperparameters and reports the result.
- **suggest_categorical** - the Trial method for choosing among named options, such as which model type to train.
- **Sampler** - the Optuna component that picks the next hyperparameters: TPESampler (default, Bayesian-style), RandomSampler, GridSampler.
- **Pruner** - the Optuna component that stops unpromising trials early from reported intermediate values, such as MedianPruner.
- **MlflowSparkStudy** - the MLflow class that runs an Optuna study's trials in parallel on PySpark executors, with MlflowStorage as the shared store.
- **Random search** - tuning by sampling hyperparameter combinations at random from the allowed ranges.
- **Bayesian search** - tuning that uses the results of earlier trials to choose the next hyperparameters, as TPE does.

## Cross-validation versus a train-validation split

A **train-validation split** divides the data once: fit on one part, score on the other. It is cheap, and the score depends on which rows landed in which part. **k-fold cross-validation** splits the data into k folds, trains k times (each time holding out one fold) and averages the scores. The Spark docs put the cost trade-off precisely: `TrainValidationSplit` "only evaluates each combination of parameters once, as opposed to k times in the case of CrossValidator. It is, therefore, less expensive, but will not produce as reliable results when the training dataset is not sufficiently large."

**[📖 ML Tuning: model selection and hyperparameter tuning](https://spark.apache.org/docs/latest/ml-tuning.html)** - CrossValidator, TrainValidationSplit and ParamGridBuilder

I measured how unstable a single split is by repeating it with five random seeds on 300 rows, against 5-fold cross-validation:

```
5 different single splits: [0.883 0.933 0.85  0.883 0.85 ] range 0.083
5-fold CV mean 0.893 std 0.036
```

The same model scored anywhere from 0.85 to 0.933 depending on the split, a range of 8 points, while the cross-validated mean (0.893) with its spread (0.036) is a more honest summary. Benefits of cross-validation: a more reliable estimate, and every row is used for both training and validation. Downsides: k times the training cost, and it needs care with time series (you cannot shuffle the future into the past). With large data, a single split is often good enough and much cheaper.

In Spark ML, "perform cross-validation as part of model fitting" is `CrossValidator(estimator=pipe, estimatorParamMaps=grid, evaluator=..., numFolds=3)`, followed by `.fit(df)`. `CrossValidator` re-fits the Estimator on the entire dataset using the best parameter map at the end.

- **Cross-validation** - estimating performance by training k times, each time validating on a different fold, and averaging the scores.
- **Train-validation split** - estimating performance from one split of the data; cheaper than cross-validation but noisier on small data.
- **ParamGridBuilder** - the Spark ML utility that builds the grid of hyperparameter combinations (a list of param maps) for a tuner.

### Counting the models trained

The guide asks you to "identify the number of models being trained in conjunction with a grid-search and cross-validation process". The formula is simple:

> models = (product of the number of values of each hyperparameter) x (number of folds)

The Spark docs show the pattern: 3 values times 2 values with 2 folds is (3 x 2) x 2 = 12 models. The guide's sample question has C with 3 values, kernel with 2 and gamma with 3, so 18 combinations, and with 5 folds that is 90 fits. I checked it by running scikit-learn's `GridSearchCV`:

```
combos 18 fits 90 +1 refit = 91
```

scikit-learn by default refits the best parameters on all the data afterwards, which is one extra model; the exam answer is 90. Spark's `CrossValidator` also re-fits on the full dataset at the end. I ran it with 3 folds and a 3 x 2 grid:

```
param maps 6
avgMetrics entries 6 ; submodels 18 (folds x maps) + 1 refit on all data
TVS submodels 6
```

6 parameter maps x 3 folds = 18 models during the search, plus the final refit; the `TrainValidationSplit` equivalent trains 6 (one per parameter map). The exam question will say "how many models are trained during the search", and the answer is combinations times folds.

## Classification metrics: F1, log loss, ROC/AUC

- **Accuracy**: share of correct predictions. Misleading on imbalanced data (above: 0.901 with recall 0.25).
- **Precision**: of the rows predicted positive, how many are positive. **Recall**: of the actual positives, how many were found.
- **F1**: scikit-learn describes the F-measure as "a weighted harmonic mean of the precision and recall"; F1 weights them equally and is best at 1 and worst at 0. Use it when both false positives and false negatives matter and the classes are imbalanced.
- **ROC AUC**: area under the ROC curve, which plots true positive rate against false positive rate across all thresholds. It measures ranking quality independent of any threshold: 0.5 is chance, 1.0 is perfect.
- **Log loss**: scikit-learn: "also called logistic regression loss or cross-entropy loss, is defined on probability estimates". It punishes confident wrong predictions heavily, so it is the metric when you care about calibrated probabilities. Lower is better.

**[📖 Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html)** - Definitions of F1, log loss and ROC AUC

The imbalance table above is a good model for how metrics disagree: balanced weights left AUC at 0.839 but moved F1 from 0.36 to 0.41 and nearly doubled log loss from 0.257 to 0.499. Neither number is wrong; they answer different questions.

## Regression metrics: RMSE, MAE, R-squared

- **MAE** (mean absolute error): the average size of the error in the target's units; each error counts in proportion to its size, so it is robust to outliers.
- **RMSE** (root mean squared error): squares errors before averaging, so large errors are penalized more; in the target's units. Choose it when big misses are especially costly.
- **R-squared**: the share of variance in the target the model explains; unit-free, 1 is perfect. scikit-learn notes R-squared gives the same ranking as squared error.

On my log-target regression, evaluated correctly in original units: `RMSE 10.6 ; MAE 5.5 ; R2 0.922`. RMSE is about twice MAE, which means some large errors exist (the target is skewed, so big values have big errors).

## Choosing the metric for the scenario

The guide asks you to "choose the most appropriate metric for a given scenario objective". Work backwards from the cost of a mistake:

| Scenario objective | Metric |
|---|---|
| Missing a positive is expensive (fraud, disease) | Recall, or F-beta weighted toward recall |
| A false alarm is expensive (spam folder) | Precision |
| Imbalanced data, both errors matter | F1 or area under the precision-recall curve |
| Rank customers by likelihood, threshold set later | ROC AUC |
| Well-calibrated probabilities needed | Log loss |
| Regression where large misses are very costly | RMSE |
| Regression with outliers you do not want to dominate | MAE |
| Explain how much variation the model captures | R-squared |

## Exponentiating log-transformed variables

If you train on `log(y)`, the model predicts `log(y)`. To interpret a prediction in original units, or to compute RMSE comparable to other models, you must apply the inverse: `exp`. Forgetting is the classic error. My results from the same model, with the same predictions:

```
RMSE in log units 0.189
RMSE wrong (log preds vs raw y) 49.6
RMSE after np.exp 10.6 ; MAE 5.5 ; R2 0.922
```

Comparing log-scale predictions against raw targets gives an absurd 49.6; exponentiating first gives 10.6 in the target's own units. (An RMSE in log units, 0.189, is a valid number but it is in different units, so you cannot compare it with a model trained on the raw scale.) One more subtlety worth knowing: `exp` of the mean of the log is the geometric-mean-type estimate, not the mean of the original variable, so back-transformed predictions can be slightly biased low; the exam only asks that you do the transformation back.

- **Exponentiate** - apply the inverse of a log transform (`exp`) so predictions and metrics are in original units.

## Model complexity and the bias-variance tradeoff

**Bias** is error from a model too simple to capture the pattern (underfitting): high error on both training and validation data. **Variance** is error from a model so flexible it learns the noise (overfitting): very low training error and much higher validation error. Complexity pushes bias down and variance up; the best model is in between. I fit decision trees of increasing depth to noisy sine-wave data:

```
depth 1 train RMSE 0.435 val RMSE 0.403
depth 3 train RMSE 0.318 val RMSE 0.362
depth None train RMSE 0.000 val RMSE 0.423
```

Depth 1 is underfit (both errors high). Depth 3 is the best on validation (0.362). The unlimited tree memorizes the training set (train RMSE 0.000) and does worse on validation than depth 3 (0.423). That is the guide's sample question in numbers. The fixes for overfitting are simpler models, regularization, more training data or fewer features; for underfitting, richer models or better features.

- **Bias** - error from a model that is too simple, which shows as high error on training and validation data (underfitting).
- **Variance** - error from a model that is too sensitive to the training data, which shows as low training error and high validation error (overfitting).
- **Regularization** - a penalty that constrains model complexity to reduce overfitting.

## Is machine learning the right approach?

New objective: "Assess whether a machine learning approach is appropriate for a business problem based on data availability, baseline performance, and ROI considerations." This is judgment, and the guide names the three tests, so answer in that order:

1. **Data availability.** Is there enough historical data, with the outcome you want to predict (labels), that reflects the conditions the model will face? No labels and no way to get them means supervised learning is not possible yet; a handful of examples means rules or a simple heuristic will do as well.
2. **Baseline performance.** What does the simplest alternative achieve: a business rule, the current manual process, or a trivial model (always predict the majority class, or the mean)? The imbalance run above is the warning: 0.901 accuracy against a 0.890 "always majority" baseline is almost no improvement. ML is worth building only if it beats the baseline by a margin that matters.
3. **ROI.** Does the value of the improvement exceed the cost of building, serving, monitoring and retraining the model? A small gain on a low-value decision, or a problem a fixed rule solves well, rarely pays for an ML system.

Signals that ML fits: a repeated decision at volume, patterns too complex for hand-written rules, data that keeps arriving, and a tolerance for some errors. Signals that it does not: a deterministic rule exists, the cost of any error is unacceptable without human review, or there is no data. This framing is general practice, not a Databricks doc; the exam objective supplies the three tests.

## Deep learning versus traditional machine learning

New objective: "Compare the computational requirements, training time, and data needs of deep learning versus traditional machine learning algorithms for a given problem."

| | Traditional ML (linear models, trees, boosting) | Deep learning (neural networks) |
|---|---|---|
| Best data type | Structured, tabular data | Unstructured data: images, audio, text |
| Data needed | Works on thousands of rows | Usually needs much more data, or a pretrained model to fine-tune |
| Compute | CPU is enough | GPUs for most real training |
| Training time | Seconds to minutes on modest data | Hours or more; tuning is slower still |
| Feature engineering | Manual features matter a lot | Learns features from raw input |
| Interpretability | Easier (coefficients, tree importances, SHAP) | Harder |

The exam-style answer: for a tabular problem of moderate size, start with gradient-boosted trees or a linear baseline; reach for deep learning when the input is unstructured, the data is large, and the accuracy gain justifies GPU cost and longer training. On Databricks, the ML runtime ships both kinds of library, and the runtime docs point custom GPU deep learning work to AI Runtime (see [note 01](01-databricks-machine-learning.md)). The table is general practice, not quoted from a Databricks page.

## Explaining predictions with SHAP

New objective: "Use SHAP values to explain individual model predictions and identify the most influential features for stakeholder communication."

A SHAP value is one feature's contribution to one prediction, measured against a base value (the model's average prediction). The contributions add up: base value plus the sum of a row's SHAP values equals that row's prediction. That additivity is what makes SHAP useful for explaining a single decision. Averaging the absolute SHAP values over many rows gives a global ranking of which features matter most.

```python
# Run locally (SHAP 0.54.1, scikit-learn 1.10.0, diabetes data, random forest)
explainer = shap.TreeExplainer(rf)
sv = explainer.shap_values(X_val)
```

```
base 151.7 sum shap 98.9 base+sum 250.6 pred 250.6
row0 top: [('bmi', 76.7), ('bp', 20.3), ('s5', -5.1)]
mean|SHAP| top: [('bmi', 30.6), ('s5', 27.2), ('bp', 8.0), ('s3', 5.1)]
```

For the first validation row, the average prediction is 151.7, and the features push it up by 98.9 to exactly the model's prediction, 250.6. The story for a stakeholder: "this patient's prediction is high mainly because of BMI (+76.7) and blood pressure (+20.3)". The third line is the global view: across the validation set, BMI and `s5` matter most. `TreeExplainer` is the fast, exact choice for tree models; SHAP has other explainers for other model types.

On Databricks, AutoML's generated notebooks include SHAP code (off by default), and MLflow can log SHAP explanations; the exam objective is about using and reading the values, which the example above covers.

**[📖 SHAP documentation](https://shap.readthedocs.io/en/latest/)** - Explainers, plots and the additivity property

- **SHAP value** - one feature's contribution to one prediction relative to the model's base value; a row's SHAP values sum to its prediction minus the base value.
- **Base value** - the model's average prediction over the background data, which SHAP contributions start from.
- **Global importance from SHAP** - the mean absolute SHAP value of each feature over many rows, used to rank the most influential features.

## Feature selection with importance scores

New objective: "Use feature importance scores to perform feature selection and reduce model complexity." Fewer features means a simpler model that is faster to train and serve, easier to explain, and less prone to overfitting on noise. The recipe: train a model, rank features by importance, keep the ones above a threshold, retrain, and compare the validation score.

Importance can come from a tree model's impurity-based `feature_importances_`, from permutation importance, or from mean absolute SHAP values. In the SHAP run above, the impurity ranking (`bmi` 0.376, `s5` 0.295, `bp` 0.085) agreed with SHAP on the top three. In scikit-learn, `SelectFromModel` does the cut. I built a classification problem with 40 features, of which 6 carry signal:

```
all 40 features CV acc 0.85 | selected 6 CV acc 0.911
```

Selecting by importance kept exactly 6 features, and 5-fold cross-validated accuracy rose from 0.85 to 0.911, because the random forest no longer wasted splits on 34 noise columns. Real data is rarely this clean, so always compare the score before and after; if it drops noticeably, the cut was too aggressive. Two cautions: impurity-based importances favor high-cardinality features, and importances from correlated features are split between them, so a feature that looks weak may matter together with its twin. Select features on training data only (inside cross-validation), or the validation score will be optimistic.

**[📖 Feature selection in scikit-learn](https://scikit-learn.org/stable/modules/feature_selection.html)** - SelectFromModel and related tools

- **Feature importance** - a score of how much a feature contributes to a model's predictions, from impurity reduction, permutation or SHAP.
- **Feature selection** - keeping only the most useful features to reduce complexity, training time and overfitting.
- **SelectFromModel** - the scikit-learn transformer that keeps the features whose importance from a fitted model is above a threshold.

## Check yourself against the objectives

Name the algorithm family for a scenario and justify it; list the imbalance remedies and say which one the problem asks for; state the Estimator and Transformer difference in one sentence; write an Optuna objective with `suggest_categorical` and say how Databricks distributes the trials; count models for a grid and fold count; pick a metric from a cost statement; diagnose over- and underfitting from two error numbers; apply the three tests for whether ML fits a problem; compare deep learning and traditional ML on data, compute and time; read a row's SHAP values; and use importances to cut features. Questions for this section are in the [Databricks ML Associate bank](../../../practice-questions/databricks-ml-associate.md).
