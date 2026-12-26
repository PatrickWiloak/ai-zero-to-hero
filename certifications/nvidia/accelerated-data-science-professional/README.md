# NVIDIA Certified Professional - Accelerated Data Science (NCP-ADS)

## Exam Overview

The NVIDIA Certified Professional - Accelerated Data Science certification validates expertise in using NVIDIA RAPIDS and GPU-accelerated tools for data science workflows including ETL, machine learning, graph analytics, and integration with Apache Spark on GPUs.

- **Exam Code:** NCP-ADS
- **Exam Duration:** 120 minutes
- **Number of Questions:** 60-70 questions
- **Exam Format:** Multiple choice
- **Cost:** $200 USD
- **Validity:** 2 years
- **Prerequisites:** Two to three years of hands-on experience in accelerated data science, with a strong foundation in machine learning and GPU-accelerated computing

## Exam Blueprint

From NVIDIA's [official exam page](https://www.nvidia.com/en-us/learn/certification/accelerated-data-science-professional/) (read 2026-12-26). Six areas, in NVIDIA's order. The page does not show a passing score.

| # | Area | Weight |
|---|------|-------:|
| 1 | Data analysis | 14% |
| 2 | Data manipulation and software literacy | 19% |
| 3 | Data preparation | 17% |
| 4 | GPU and cloud computing | 16% |
| 5 | Machine learning | 15% |
| 6 | MLOps | 19% |

The exam covers a whole data science workflow. The first four notes are organised by RAPIDS library (RAPIDS overview, cuDF and cuML, cuGraph, Spark and Dask). The fifth covers the workflow around them, and a few objectives point to other pages. NVIDIA repeats some objectives in more than one area. Its separate [study guide](https://www.nvidia.com/en-us/learn/certification/accelerated-data-science-professional/) (linked from the exam page) adds a few that the exam page does not list, including choosing how to split data ("Choosing a split") and scaling inference across nodes ("One GPU or several"), both in [05-data-science-workflow.md](notes/05-data-science-workflow.md).

### 1. Data analysis (14%)

| Objective | Where to study it |
|-----------|-------------------|
| Detecting anomalies in a time-series dataset. | "Anomalies in a time series" in [05-data-science-workflow.md](notes/05-data-science-workflow.md) |
| Conducting time-series analysis. | [Time-Series Forecasting](../../../learn/concepts/time-series-forecasting.md) (methods, on the CPU). GPU time-series methods are named in the [fact sheet](fact-sheet.md) under cuML |
| Creating and analyzing graph data using something like cuGraph. | [03-cugraph.md](notes/03-cugraph.md) |
| Identifying how much data is big data (or when to use which acceleration method). | "Scaling Patterns" in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) |
| Performing exploratory data analysis (EDA). | "Look before you prep" in [Feature Engineering and Data Prep](../../../learn/concepts/feature-engineering-and-data-prep.md) |
| Visualizing time-series data. | "Plotting a time series" in [05-data-science-workflow.md](notes/05-data-science-workflow.md) |

### 2. Data manipulation and software literacy (19%)

| Objective | Where to study it |
|-----------|-------------------|
| Designing and implementing extract, transform, and load (ETL) workflows using accelerated ETL processes. | "GPU-Accelerated ETL Pipelines" in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) |
| Implementing data caching to reduce shuffle. | "Caching to avoid a shuffle" in [05-data-science-workflow.md](notes/05-data-science-workflow.md); `persist()` under "Dask-cuDF Best Practices" in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) |
| Using distributed data processing frameworks for processing big data. | Dask-cuDF and the cuDF plugin for Apache Spark in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) |
| Implementing data parallelism using Dask for multi-GPU scaling. | "Dask-cuDF for Multi-GPU Processing" in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) |
| Profiling deep learning models using tools such as DLProf. | "DLProf and what replaced it" in [05-data-science-workflow.md](notes/05-data-science-workflow.md); "NVIDIA Nsight Systems" in [NCP-AII performance tuning](../ai-infrastructure-professional/notes/05-performance-tuning.md) |
| Determining the optimal data processing library to use for varying dataset sizes. | "Scaling Patterns" in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md); "CPU to GPU Mapping" in [01-rapids-overview.md](notes/01-rapids-overview.md) |

### 3. Data preparation (17%)

| Objective | Where to study it |
|-----------|-------------------|
| Performing data cleansing and preprocessing using cuDF and pandas. | "DataFrame Operations" in [02-cudf-cuml.md](notes/02-cudf-cuml.md); missing values, with pandas, in [Feature Engineering and Data Prep](../../../learn/concepts/feature-engineering-and-data-prep.md) |
| Transforming and standardizing data. | "Numbers: scaling and shape" in [Feature Engineering and Data Prep](../../../learn/concepts/feature-engineering-and-data-prep.md) |
| Standardizing data as needed to ensure uniformity across features. | "Numbers: scaling and shape" in [Feature Engineering and Data Prep](../../../learn/concepts/feature-engineering-and-data-prep.md) |
| Generating synthetic data to augment datasets using cuDF and NVIDIA RAPIDS. | "Synthetic data" in [05-data-science-workflow.md](notes/05-data-science-workflow.md) |
| Identifying and acquiring datasets. | "Finding and acquiring data" in [05-data-science-workflow.md](notes/05-data-science-workflow.md) |
| Monitoring data processing pipelines to recognize bottlenecks. | The Dask dashboard and Spark GPU utilization in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) (in short) |
| Processing, organizing, and storing datasets. | "Data Loading" in [02-cudf-cuml.md](notes/02-cudf-cuml.md); Parquet and ETL output in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) |

### 4. GPU and cloud computing (16%)

| Objective | Where to study it |
|-----------|-------------------|
| Analyzing graph data using GPU-accelerated tools like cuGraph. | [03-cugraph.md](notes/03-cugraph.md) |
| Optimizing performance of the data science process through GPU acceleration. | "GPU-Accelerated Data Science Benefits" and "Memory Management with RMM" in [01-rapids-overview.md](notes/01-rapids-overview.md); "Performance Best Practices" in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) |
| Describing, following, and executing the CRISP-DM process. | "CRISP-DM" in [05-data-science-workflow.md](notes/05-data-science-workflow.md) |
| Utilizing dependency management frameworks, such as Docker and Conda, to manage software-versioning conflicts. | "Installation and Setup" in [01-rapids-overview.md](notes/01-rapids-overview.md) |
| Determining the optimal data type choice for each feature. | "Memory Optimization" in [02-cudf-cuml.md](notes/02-cudf-cuml.md) |
| Comparing frameworks' performance by designing and implementing a benchmark. | "Designing a benchmark" in [05-data-science-workflow.md](notes/05-data-science-workflow.md) |

### 5. Machine learning (15%)

| Objective | Where to study it |
|-----------|-------------------|
| Feature engineering. | [Feature Engineering and Data Prep](../../../learn/concepts/feature-engineering-and-data-prep.md) |
| Identifying how much data is big data (or when to use which acceleration method). | "Scaling Patterns" in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) |
| Performing rapid experimentation to find the balance between model accuracy and inference performance. | "Balancing accuracy and inference speed" in [05-data-science-workflow.md](notes/05-data-science-workflow.md) |
| Optimizing hyperparameters of machine learning models. | "Hyperparameter Tuning" in [02-cudf-cuml.md](notes/02-cudf-cuml.md) |
| Training machine learning models, comparing single-GPU and multi-GPU scenarios. | "One GPU or several" in [05-data-science-workflow.md](notes/05-data-science-workflow.md); cuML training in [02-cudf-cuml.md](notes/02-cudf-cuml.md) |
| Using GPU memory-optimization techniques, such as batching and mixed precision, to train machine learning models. | "Memory Reduction Techniques" in [NCP-AII performance tuning](../ai-infrastructure-professional/notes/05-performance-tuning.md) |

### 6. MLOps (19%)

| Objective | Where to study it |
|-----------|-------------------|
| Determining the optimal data type choice for each feature. | "Memory Optimization" in [02-cudf-cuml.md](notes/02-cudf-cuml.md) |
| Assessing and verifying the memory size of a dataset. | "How much memory a dataset needs" in [05-data-science-workflow.md](notes/05-data-science-workflow.md) |
| Comparing the required memory with the available memory on a device. | "How much memory a dataset needs" in [05-data-science-workflow.md](notes/05-data-science-workflow.md); "Memory Best Practices" in [01-rapids-overview.md](notes/01-rapids-overview.md) |
| Performing benchmarking and optimizing different GPU-accelerated workflows. | "Designing a benchmark" in [05-data-science-workflow.md](notes/05-data-science-workflow.md); "Performance Tuning" in [04-gpu-etl-spark.md](notes/04-gpu-etl-spark.md) |
| Deploying and monitoring models in production. | [Deploy a Machine Learning Model](../../../build/projects/deploy-ml-model.md); "Model Monitoring" in [AI/ML Pipeline](../../../build/patterns/ai-ml-pipeline.md) |

## Quick Links
- **[NVIDIA Certification Program](https://www.nvidia.com/en-us/learn/certification/)** - Registration
- **[RAPIDS Documentation](https://docs.nvidia.com/datascience/)** - Complete RAPIDS reference (moved from docs.rapids.ai to docs.nvidia.com)
- **[cuDF Documentation](https://docs.nvidia.com/cudf/latest/)** - GPU DataFrames
- **[cuML Documentation](https://docs.nvidia.com/cuml/latest/)** - GPU Machine Learning
- **[cuGraph Documentation](https://docs.nvidia.com/cugraph/latest/)** - GPU Graph Analytics
- **[cuDF plugin for Apache Spark](https://docs.nvidia.com/cudf-spark/latest/)** - Spark on GPU (formerly the RAPIDS Accelerator for Apache Spark)

## Career Benefits

### Job Opportunities
- GPU Data Scientist
- ML Engineer (GPU-accelerated)
- Data Engineering Lead
- AI/ML Platform Engineer
- High-Performance Analytics Engineer
