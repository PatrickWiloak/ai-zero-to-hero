# NCP-ADS Accelerated Data Science Professional Study Plan

> **Exam blueprint:** NVIDIA weights the exam across six areas: Data analysis (14%), Data manipulation and software literacy (19%), Data preparation (17%), GPU and cloud computing (16%), Machine learning (15%) and MLOps (19%). The [README](README.md) maps each objective to study material. The weekly schedule below is organised by topic, not by these areas. MLOps and Data manipulation and software literacy are the two largest areas (19% each). Start MLOps with [the data science workflow note](notes/05-data-science-workflow.md): memory, benchmarks, splits and scaling.

## 8-Week Intensive Study Schedule

### Phase 1: Foundation (Weeks 1-2)

#### Week 1: RAPIDS Fundamentals and cuDF
- [ ] Install RAPIDS environment (conda or Docker)
- [ ] Study RAPIDS ecosystem components
- [ ] Learn cuDF data loading (CSV, Parquet, JSON)
- [ ] Practice DataFrame operations (filter, groupby, merge)
- [ ] Understand pandas vs cuDF differences
- [ ] **Reference:** [RAPIDS Docs](https://docs.nvidia.com/datascience/)

#### Week 2: cuML Machine Learning
- [ ] Study cuML algorithm categories
- [ ] Practice classification (Random Forest, Logistic Regression)
- [ ] Practice clustering (K-Means, DBSCAN)
- [ ] Learn dimensionality reduction (PCA, UMAP)
- [ ] Study model evaluation and cross-validation
- [ ] **Reference:** [cuML Docs](https://docs.nvidia.com/cuml/latest/)

### Phase 2: Advanced Topics (Weeks 3-5)

#### Week 3: cuGraph and Graph Analytics
- [ ] Study graph construction from cuDF edge lists
- [ ] Practice PageRank, BFS, SSSP algorithms
- [ ] Learn community detection (Louvain, Leiden)
- [ ] Integrate cuGraph results with cuDF analysis
- [ ] **Reference:** [cuGraph Docs](https://docs.nvidia.com/cugraph/latest/)

#### Week 4: GPU ETL and Dask-cuDF
- [ ] Build GPU-accelerated ETL pipelines with cuDF
- [ ] Set up Dask-cuDF for multi-GPU processing
- [ ] Practice scaling from single to multi-GPU
- [ ] Study memory management and RMM

#### Week 5: Spark Integration
- [ ] Configure the cuDF plugin for Apache Spark (formerly the RAPIDS Accelerator for Apache Spark)
- [ ] Run Spark queries with GPU acceleration
- [ ] Study supported vs unsupported operations
- [ ] Practice performance tuning
- [ ] **Reference:** [cuDF plugin for Apache Spark Docs](https://docs.nvidia.com/cudf-spark/latest/)

### Phase 3: Review and Exam Prep (Weeks 6-8)
- [ ] Study [05-data-science-workflow.md](notes/05-data-science-workflow.md) (CRISP-DM, time series, benchmarks, splits, scaling)
- [ ] Work through scenario-based questions
- [ ] Review all domain areas
- [ ] Focus on API knowledge and code patterns
- [ ] Full-length practice sessions

## Self-Assessment Questions
- Can I write cuDF code for common DataFrame operations?
- Do I know which cuML algorithms are available and their API?
- Can I build and analyze a graph with cuGraph?
- Do I understand Dask-cuDF scaling patterns?
- Can I configure the cuDF plugin for Spark for GPU acceleration?
