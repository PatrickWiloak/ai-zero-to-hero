# Databricks Certified Machine Learning Associate

**Last reviewed:** 2026-12-19. Logistics and outline checked against the [exam guide PDF](https://www.databricks.com/sites/default/files/2026-11/Databricks-Certified-Machine-Learning-Associate-Transition-Exam-Guide-Dec-9-2026.pdf) (titled "December 2026"; exam published and guide updated December 9, 2026), which is the guide the [official exam page](https://www.databricks.com/learn/certification/machine-learning-associate) links to. On 2026-12-19 the exam page's own summary still showed the old figures (48 questions, four languages, weights 38/19/31/12 and the section name "ML Workflows"); this guide follows the exam guide PDF where the two disagree.

> **Changed 2026-12-09.** New exam version: 45 scored questions (was 48), English only for now, Optuna replaces Hyperopt, AutoML objectives removed, SHAP, feature selection, autologging and monitoring added, and Section 4 is now Model Deployment and Monitoring (13%).

## Exam Overview

The certification assesses whether you can use Databricks for basic machine learning tasks: Unity Catalog and selected MLflow features, data exploration and feature engineering, model training, tuning, evaluation, interpretation and selection, and deploying and monitoring models. Passing means you can complete basic ML tasks with Databricks and its tools.

**Exam Details (from the exam guide):**
- **Exam name:** Databricks Certified Machine Learning Associate (Databricks publishes no exam code)
- **Duration:** 90 minutes (time for unscored items is already included)
- **Number of Questions:** 45 scored multiple-choice and multiple-selection questions; up to 10 more unscored items may appear and are not identified
- **Passing Score:** Not published by Databricks (the exam page FAQ says it is set statistically and can shift as the exam is updated)
- **Registration fee:** USD 200 plus applicable taxes (exam guide, checked 2026-12-19); the exam page FAQ says each retake costs the full fee and you can retake after 14 days
- **Delivery:** Online proctored or test center
- **Languages:** English; the guide says "other languages to follow"
- **Code:** Python for all machine learning code; non-ML data manipulation may be shown in SQL (exam page)
- **Test aids:** None allowed
- **Validity:** 2 years; recertify by taking the current live exam
- **Prerequisites:** None required; related training highly recommended. Six months of hands-on Databricks experience is recommended

## Exam Outline

Four sections, in the guide's order. Each note in [notes/](notes/01-databricks-machine-learning.md) covers one section, objective by objective.

| # | Section | Weight | Note |
|---|---------|-------:|------|
| 1 | Databricks Machine Learning | 36% | [01-databricks-machine-learning.md](notes/01-databricks-machine-learning.md) |
| 2 | Data Processing | 20% | [02-data-processing.md](notes/02-data-processing.md) |
| 3 | Model Development | 31% | [03-model-development.md](notes/03-model-development.md) |
| 4 | Model Deployment and Monitoring | 13% | [04-model-deployment.md](notes/04-model-deployment.md) |

### Section 1: Databricks Machine Learning (36%)
- Identify the best practices of an MLOps strategy
- Identify the advantages of using ML runtimes
- Identify the benefits of creating feature store tables at the account level in Unity Catalog in Databricks vs at the workspace level
- Create a feature store table in Unity Catalog
- Write data to a feature store table
- Train a model with features from a feature store table
- Score a model using features from a feature store table
- Describe the differences between online and offline feature tables
- Identify the best run using the MLflow Client API
- Manually log metrics, artifacts, and models in an MLflow Run
- Identify information available in the MLflow UI
- Register a model using the MLflow Client API in the Unity Catalog registry
- Identify benefits of registering models in the Unity Catalog registry over the workspace registry
- Identify scenarios where promoting code is preferred over promoting models and vice versa
- Set or remove a tag for a model
- Promote a challenger model to a champion model using aliases
- Compare the performance of two MLflow runs to select a model for production *(new)*
- Use Autologging to simplify the capture of performance metrics and hyperparameters *(new)*

### Section 2: Data Processing (20%)
- Compute summary statistics on a Spark DataFrame using .summary() or dbutils data summaries
- Remove outliers from a Spark DataFrame based on standard deviation or IQR
- Create visualizations for categorical or continuous features
- Compare two categorical or two continuous features using the appropriate method
- Compare and contrast imputing missing values with the mean or median or mode value
- Impute missing values with the mode, mean, or median value
- Use one-hot encoding for categorical features
- Identify and explain the model types or data sets for which one-hot encoding is or is not appropriate
- Identify scenarios where log scale transformation is appropriate

### Section 3: Model Development (31%)
- Use ML foundations to select the appropriate algorithm for a given model scenario
- Identify methods to mitigate data imbalance in training data
- Compare estimators and transformers
- Develop a training pipeline
- Perform random or grid search or Bayesian search as a method for tuning hyperparameters
- Parallelize single node models for hyperparameter tuning
- Describe the benefits and downsides of using cross-validation over a train-validation split
- Perform cross-validation as a part of model fitting
- Identify the number of models being trained in conjunction with a grid-search and cross-validation process
- Use common classification metrics: F1, Log Loss, ROC/AUC, etc
- Use common regression metrics: RMSE, MAE, R-squared, etc
- Choose the most appropriate metric for a given scenario objective
- Identify the need to exponentiate log-transformed variables before calculating evaluation metrics or interpreting predictions
- Assess the impact of model complexity and the bias variance tradeoff on model performance
- Use Optuna to perform distributed hyperparameter tuning *(new, replaces Hyperopt's fmin)*
- Assess whether a machine learning approach is appropriate for a business problem based on data availability, baseline performance, and ROI considerations *(new)*
- Compare the computational requirements, training time, and data needs of deep learning versus traditional machine learning algorithms for a given problem *(new)*
- Use SHAP values to explain individual model predictions and identify the most influential features for stakeholder communication *(new)*
- Use feature importance scores to perform feature selection and reduce model complexity *(new)*

### Section 4: Model Deployment and Monitoring (13%)
- Identify the differences and advantages of model serving approaches: batch, realtime, and streaming
- Deploy a custom model to a model endpoint
- Use pandas to perform batch inference
- Identify how streaming inference is performed with Lakeflow pipelines *(was Delta Live Tables)*
- Deploy and query a model for realtime inference
- Split data between endpoints for realtime inference
- Detect various drift types using Databricks Data profiling *(new)*
- Create a custom metric to support a given ML modeling need *(new)*
- Choose a deploy code or deploy model approach based on model size, training cost, and organizational complexity *(new)*

## Things that changed or are easy to get wrong

- **Optuna, not Hyperopt.** The objective is "Use Optuna to perform distributed hyperparameter tuning", and the guide's sample question tests `trial.suggest_categorical`. Databricks docs say open-source Hyperopt is no longer maintained and is not in Databricks Runtime ML after 16.4 LTS ML. Study material built around `fmin` and `SparkTrials` is for the retired exam.
- **AutoML is no longer an objective.** It still exists on Databricks, so it can appear as a distractor.
- **Data profiling is the monitoring tool.** It is the feature formerly called Lakehouse Monitoring; drift is computed against the previous window (consecutive) or a baseline table (baseline).
- **Unity Catalog models use aliases, not stages.** "Staging" and "Production" stage transitions belong to the legacy workspace registry.
- **Create feature tables with `FeatureEngineeringClient.create_table`**, then write data. There is no SQL `AS FEATURE STORE` clause.
- **Lakeflow pipelines** is the guide's name for what used to be Delta Live Tables.

## Study Approach

Read the four notes in order; each ends with the objectives to check yourself against. Run the small code samples in a scratch virtual environment (scikit-learn, Optuna, SHAP, MLflow and PySpark all run locally) and use Databricks Free Edition (named in the exam guide) for the Unity Catalog, feature table, serving and data profiling parts, which cannot be reproduced locally. Then work through the [practice questions](../../practice-questions/databricks-ml-associate.md). See [practice-plan.md](practice-plan.md) for a schedule and [strategy.md](strategy.md) for exam tactics.

## Study Resources

- **[📖 Exam page](https://www.databricks.com/learn/certification/machine-learning-associate)** - Registration and the exam guide link
- **[📖 Databricks documentation](https://docs.databricks.com/)** - The guide says to study the current, non-deprecated docs for each platform area
- **[📖 AI Prep Guide](https://www.databricks.com/sites/default/files/2026-06/ai-prep-guide-any-databricks-certification.pdf)** - Databricks' guide to using an AI chatbot as a study aid, referenced by the exam guide (not reviewed here)
- **[📖 MLflow documentation](https://mlflow.org/docs/latest/index.html)** - Open-source MLflow reference
- **[📖 Optuna documentation](https://optuna.readthedocs.io/en/stable/)** - Studies, trials, samplers and pruners
- **[📖 Spark ML guide](https://spark.apache.org/docs/latest/ml-guide.html)** - Pipelines, features and tuning

Databricks lists these courses as recommended preparation: instructor-led Machine Learning with Databricks, and self-paced Data Preparation for Machine Learning, Machine Learning Model Deployment, Machine Learning Model Development and Machine Learning Operations in Databricks Academy.

## File Index

| File | Description |
|------|-------------|
| [fact-sheet.md](fact-sheet.md) | Exam logistics, the outline and the key facts with documentation links |
| [practice-plan.md](practice-plan.md) | Week-by-week study schedule |
| [scenarios.md](scenarios.md) | Exam-style scenarios with solutions |
| [strategy.md](strategy.md) | Exam tactics and time management |
| [notes/01-databricks-machine-learning.md](notes/01-databricks-machine-learning.md) | Section 1 |
| [notes/02-data-processing.md](notes/02-data-processing.md) | Section 2 |
| [notes/03-model-development.md](notes/03-model-development.md) | Section 3 |
| [notes/04-model-deployment.md](notes/04-model-deployment.md) | Section 4 |
