# Databricks Certified Machine Learning Professional

## Exam Overview

The Databricks Certified Machine Learning Professional certification validates advanced machine learning engineering skills on the Databricks Lakehouse Platform. This certification targets experienced ML engineers and data scientists who design, implement, and manage production ML systems including feature stores, ML pipelines, model serving, and monitoring.

**Exam Details:**
- **Exam Code:** Databricks Certified Machine Learning Professional
- **Duration:** 120 minutes
- **Number of Questions:** 59 scored multiple-choice questions, plus up to 10 unscored ones
- **Passing Score:** Not published by Databricks
- **Cost:** $200 USD, plus taxes where they apply
- **Delivery:** Online proctored or at a test center
- **Validity:** 2 years
- **Prerequisites:** None required; one year of hands-on Databricks experience with the exam's topics is recommended

## Exam Blueprint

From Databricks' [official exam page](https://www.databricks.com/learn/certification/machine-learning-professional) and the exam guide PDF it links (both read 2026-12-26; the guide is dated 2025-09-30). Three sections:

| # | Area | Weight |
|---|------|-------:|
| 1 | Model Development | 44% |
| 2 | ML Ops | 44% |
| 3 | Model Deployment | 12% |

This guide's seven notes are organised by topic, and the first five predate the current exam guide (it was published on 2025-09-30). In particular, tuning is now tested with Optuna and Ray, not Hyperopt, and Spark ML is a large part of Model Development. The ML Associate notes are newer and cover several of these objectives, so the tables link to them. Databricks has also renamed some features: its docs now call Lakehouse Monitoring "data profiling", while the exam guide keeps the older name.

### 1. Model Development (44%)

**Using Spark ML**

| Objective | Where to study it |
|-----------|-------------------|
| Identify when SparkML is recommended based on the data, model, and use case requirements. | "When Spark ML is the right choice" in [06-distributed-training.md](notes/06-distributed-training.md); "Choosing an algorithm for a scenario" in [ML Associate: model development](../ml-associate/notes/03-model-development.md) |
| Construct an ML pipeline using SparkML. | "Estimators and transformers; building a training pipeline" in [ML Associate: model development](../ml-associate/notes/03-model-development.md) |
| Apply the appropriate estimator and/or transformer given a use case. | "Estimators and transformers; building a training pipeline" in [ML Associate: model development](../ml-associate/notes/03-model-development.md) |
| Tune a SparkML model using MLlib. | "Cross-validation versus a train-validation split" in [ML Associate: model development](../ml-associate/notes/03-model-development.md) |
| Evaluate a SparkML model. | The metrics sections in [ML Associate: model development](../ml-associate/notes/03-model-development.md) |
| Score a Spark ML model for a batch or streaming use case. | "Batch Inference Deployment" in [04-deployment-serving.md](notes/04-deployment-serving.md); "Streaming inference with Lakeflow pipelines" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) |
| Select SparkML model or single node model for an inference based on type: batch, real-time, streaming. | "Batch, real-time and streaming" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) |

**Scaling and tuning**

| Objective | Where to study it |
|-----------|-------------------|
| Scale distributed training pipelines using SparkML and pandas Function APIs/UDFs. | "Four ways to spread the work" and "Training one model per group with the pandas Function API" in [06-distributed-training.md](notes/06-distributed-training.md) |
| Perform distributed hyperparameter tuning using Optuna and integrate it with MLflow. | "Distributed tuning on Databricks" in [ML Associate: model development](../ml-associate/notes/03-model-development.md) (`MlflowSparkStudy`) |
| Perform distributed hyperparameter tuning using Ray. | "Tuning with Ray" in [06-distributed-training.md](notes/06-distributed-training.md) |
| Evaluate the trade-offs between vertical and horizontal scaling for machine learning workloads in Databricks environments. | "A bigger machine or more machines" in [06-distributed-training.md](notes/06-distributed-training.md) |
| Evaluate and select appropriate parallelization (model parallelism, data parallelism) strategies for large-scale ML training. | "Distributed Training" in [03-advanced-ml.md](notes/03-advanced-ml.md) |
| Compare Ray and Spark for distributing ML training workloads. | "Ray or Spark" in [06-distributed-training.md](notes/06-distributed-training.md) |
| Use the Pandas Function API to parallelize group-specific model training and perform inference. | "Training one model per group with the pandas Function API" in [06-distributed-training.md](notes/06-distributed-training.md) |

**Advanced MLflow usage**

| Objective | Where to study it |
|-----------|-------------------|
| Utilize nested runs using MLflow for tracking complex experiments. | One paragraph on parent and nested runs under "Distributed tuning on Databricks" in [ML Associate: model development](../ml-associate/notes/03-model-development.md) |
| Log custom metrics, parameters, and artifacts programmatically in MLflow to track advanced experimentation workflows. | "MLflow: finding the best run, logging, and the UI" in [ML Associate: Databricks machine learning](../ml-associate/notes/01-databricks-machine-learning.md) |
| Create custom model objects using real-time feature engineering. | "Features at request time" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md); "Custom MLflow Models (PyFunc)" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md) |

**Advanced Feature Store concepts**

| Objective | Where to study it |
|-----------|-------------------|
| Ensure point-in-time correctness in feature lookups to prevent data leakage during model training and inference. | "Point-in-Time Lookups" in [01-feature-engineering.md](notes/01-feature-engineering.md) |
| Build automated pipelines for feature computation using the FeatureEngineering Client. | "Feature Store Architecture" in [01-feature-engineering.md](notes/01-feature-engineering.md); "Create and write" in [ML Associate: Databricks machine learning](../ml-associate/notes/01-databricks-machine-learning.md) |
| Configure online tables for low-latency applications using Databricks SDK. | "Online stores with the SDK" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md); "Online versus offline feature tables" in [ML Associate: Databricks machine learning](../ml-associate/notes/01-databricks-machine-learning.md) |
| Design scalable solutions for ingesting and processing streaming data to generate features in real time. | "Features from a stream" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md) |
| Develop on-demand features using feature serving for consistent use across training and production environments. | "Features at request time" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md) |

### 2. ML Ops (44%)

**Model lifecycle management**

| Objective | Where to study it |
|-----------|-------------------|
| Describe and implement the architecture components of model lifecycle pipelines used to manage environment transitions in the deploy code strategy. | "Deploy code or deploy model" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md); "CI/CD for ML" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md) |
| Map Databricks features to activities of the model lifecycle management process. | "Model Lifecycle Management" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md); "MLOps strategy and best practices" in [ML Associate: Databricks machine learning](../ml-associate/notes/01-databricks-machine-learning.md) |

**Validation testing**

| Objective | Where to study it |
|-----------|-------------------|
| Implement unit tests for individual functions in Databricks notebooks to ensure they produce expected outputs when given specific inputs. | "Unit tests for notebook functions" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md) |
| Identify types of testing performed (unit and integration) in various environment stages (dev, test, prod, etc.). | "Integration tests for the whole pipeline" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md); "CI/CD for ML" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md) |
| Design an integration test for machine learning systems that incorporates common pipelines: feature engineering, training, evaluation, deployment, and inference. | "Integration tests for the whole pipeline" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md); "Model Validation Gates" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md) |
| Compare the benefits and challenges of approaches for organizing functions and unit tests. | "Where functions and tests can live" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md) |

**Environment architectures**

| Objective | Where to study it |
|-----------|-------------------|
| Design and implement scalable Databricks environments for machine learning projects using best practices. | "CI/CD for ML" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md); "MLOps strategy and best practices" in [ML Associate: Databricks machine learning](../ml-associate/notes/01-databricks-machine-learning.md) |
| Define and configure Databricks ML assets using DABs (Databricks Asset Bundles): model serving endpoints, MLflow experiments, ML registered models. | "Declaring ML assets in a bundle" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md) |

**Automated retraining**

| Objective | Where to study it |
|-----------|-------------------|
| Implement automated retraining workflows that can be triggered by data drift detection or performance degradation alerts. | "Automated Retraining" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md); "Retraining Triggers" in [05-monitoring.md](notes/05-monitoring.md) |
| Develop a strategy for selecting top-performing models during automated retraining. | "Model Validation Gates" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md); "Comparing two runs to choose a production model" in [ML Associate: Databricks machine learning](../ml-associate/notes/01-databricks-machine-learning.md) |

**Drift detection and Lakehouse Monitoring**

| Objective | Where to study it |
|-----------|-------------------|
| Apply any statistical tests from the drift metrics table in Lakehouse Monitoring to detect drift in numerical and categorical data and evaluate the significance of observed changes. | "The statistics" under "Detecting drift with data profiling" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md); "Statistical Tests for Drift" in [05-monitoring.md](notes/05-monitoring.md) |
| Identify the data table type and Lakehouse Monitoring feature that will resolve a use case need and explain why. | The three profile types under "Detecting drift with data profiling" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) |
| Build a monitor for a snapshot, time series, or inference table using Lakehouse Monitoring. | "Detecting drift with data profiling" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) (current API, inference profile); "Lakehouse Monitoring" in [05-monitoring.md](notes/05-monitoring.md) (older API, time series) |
| Identify the key components of common monitoring pipelines: logging, drift detection, model performance, model health, etc. | "Model Performance Monitoring" in [05-monitoring.md](notes/05-monitoring.md); "Inference Tables" in [04-deployment-serving.md](notes/04-deployment-serving.md) |
| Design and configure alerting mechanisms to notify stakeholders when drift metrics exceed predefined thresholds. | SQL alerts on the metric tables, under "Detecting drift with data profiling" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) (in short) |
| Detect data drift by comparing current data distributions to a known baseline or between successive time windows. | Baseline and consecutive drift under "Detecting drift with data profiling" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) |
| Evaluate model performance trends over time using an inference table. | "Model Performance Monitoring" in [05-monitoring.md](notes/05-monitoring.md); "Inference Tables" in [04-deployment-serving.md](notes/04-deployment-serving.md) |
| Define custom metrics in Lakehouse Monitoring metrics tables. | "Creating a custom metric" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) |
| Evaluate metrics based on different data granularities and feature slicing. | "Monitoring by slice and time window" in [07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md); granularities under "Detecting drift with data profiling" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) |
| Monitor endpoint health by tracking infrastructure metrics such as latency, request rate, error rate, CPU usage, and memory usage. | "Cost and Operational Monitoring" in [05-monitoring.md](notes/05-monitoring.md) (in short) |

### 3. Model Deployment (12%)

**Deployment strategies**

| Objective | Where to study it |
|-----------|-------------------|
| Compare deployment strategies (e.g. blue-green and canary) and evaluate their suitability for high-traffic applications. | "Deployment Strategies" in [04-deployment-serving.md](notes/04-deployment-serving.md) |
| Implement a model rollout strategy using Databricks Model Serving. | "Splitting data between endpoints" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md); "A/B Testing" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md) |

**Custom model serving**

| Objective | Where to study it |
|-----------|-------------------|
| Register a custom PyFunc model and log custom artifacts in Unity Catalog. | "Custom MLflow Models (PyFunc)" in [02-mlops-pipeline.md](notes/02-mlops-pipeline.md); "The Unity Catalog model registry" in [ML Associate: Databricks machine learning](../ml-associate/notes/01-databricks-machine-learning.md) |
| Query custom models via REST API or MLflow Deployments SDK. | "Model Serving Endpoints" in [04-deployment-serving.md](notes/04-deployment-serving.md) (REST); "Querying a model for real-time inference" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) |
| Deploy custom model objects using MLflow deployments SDK, REST API or user interface. | "Deploying a custom model to a model endpoint" in [ML Associate: deployment and monitoring](../ml-associate/notes/04-model-deployment.md) |

## Key Concepts to Master

### Production ML Architecture
- End-to-end ML pipeline design
- Feature Store as the central feature management layer
- Model Registry as the model governance layer
- Serving layer for inference (real-time and batch)
- Monitoring layer for drift detection

### MLOps Best Practices
- Version control for code, data, and models
- Automated testing (unit, integration, model validation)
- Continuous training pipelines
- Model governance and approval workflows
- Rollback strategies for failed deployments

### Advanced Techniques
- Distributed hyperparameter tuning at scale
- Multi-GPU training strategies
- Custom MLflow model flavors
- Feature Store point-in-time correctness
- Model explainability (SHAP, LIME)

## Study Approach

### Phase 1: Advanced Foundations (Week 1-3)
1. Master Feature Store APIs and design patterns
2. Deep dive into MLflow Model Registry advanced features
3. Study distributed training frameworks
4. Review advanced hyperparameter tuning

### Phase 2: Production Systems (Week 4-6)
1. Design end-to-end ML pipelines with orchestration
2. Implement model serving and A/B testing
3. Study monitoring and drift detection
4. Practice CI/CD for ML workflows

### Phase 3: Exam Preparation (Week 7-8)
1. Take practice exams under timed conditions
2. Focus on Model Development and ML Ops scenarios (44% of the exam each)
3. Review complex pipeline design questions
4. Practice explaining deployment tradeoffs

## Study Resources

- **[Databricks Academy](https://www.databricks.com/learn)** - ML Professional learning path
- **[Exam Guide](https://www.databricks.com/learn/certification/machine-learning-professional)** - Official exam page
- **[MLflow Documentation](https://mlflow.org/docs/latest/index.html)** - MLflow reference
- **[Feature Store Documentation](https://docs.databricks.com/en/machine-learning/feature-store/index.html)** - Feature Store guide
- **[Model Serving Documentation](https://docs.databricks.com/en/machine-learning/model-serving/index.html)** - Model serving guide

## Tips for Success

1. **Two sections carry the exam** - Model Development and ML Ops are 44% each; Model Deployment is 12%
2. **Feature Store mastery** - Understand online/offline stores and point-in-time lookups
3. **Think production-first** - Every answer should consider scalability and reliability
4. **Testing** - Know unit and integration tests for ML code and which environment each belongs in
5. **Drift detection** - Understand statistical methods for identifying drift
6. **Custom pyfunc models** - Know when and how to create custom MLflow models
7. **Scaling and tuning** - Know Spark ML, pandas Function APIs, Optuna and Ray, and when to use each
8. **CI/CD for ML** - Know how to automate model testing and deployment
9. **Scenario-based questions** - Professional questions require deeper reasoning
10. **Time management** - 2 minutes per question; budget extra time for complex scenarios

## File Index

| File | Description |
|------|-------------|
| [fact-sheet.md](fact-sheet.md) | Comprehensive reference with documentation links |
| [practice-plan.md](practice-plan.md) | Week-by-week study schedule with checkboxes |
| [scenarios.md](scenarios.md) | Exam-style scenarios with solutions |
| [strategy.md](strategy.md) | Study phases, resources, and exam tactics |
| [notes/01-feature-engineering.md](notes/01-feature-engineering.md) | Feature Store and feature engineering |
| [notes/02-mlops-pipeline.md](notes/02-mlops-pipeline.md) | MLOps and ML pipeline design |
| [notes/03-advanced-ml.md](notes/03-advanced-ml.md) | Advanced ML techniques |
| [notes/04-deployment-serving.md](notes/04-deployment-serving.md) | Model deployment and serving |
| [notes/05-monitoring.md](notes/05-monitoring.md) | Model monitoring and drift detection |
| [notes/06-distributed-training.md](notes/06-distributed-training.md) | Spark ML, pandas Function APIs, Ray and scaling choices |
| [notes/07-testing-and-realtime-features.md](notes/07-testing-and-realtime-features.md) | Tests, asset bundles, real-time features and sliced monitoring |
