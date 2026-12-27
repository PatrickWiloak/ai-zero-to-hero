# NVIDIA Certified Professional - Generative AI & LLMs (NCP-GENL)

## Exam Overview

The NVIDIA Certified Professional - Generative AI & LLMs certification validates your ability to design, train, fine-tune, and deploy cutting-edge large language models using NVIDIA technologies. This certification targets AI engineers and ML practitioners who build production-grade generative AI systems leveraging the NVIDIA AI stack including NeMo Framework, TensorRT-LLM, and NVIDIA Inference Microservices.

- **Exam Code:** NCP-GENL
- **Exam Duration:** 120 minutes
- **Number of Questions:** 60-70 questions
- **Exam Format:** Multiple choice
- **Cost:** $200 USD
- **Validity:** 2 years
- **Prerequisites:** 2-3 years of practical experience in AI or ML roles working with large language models

## Exam Blueprint

From NVIDIA's [official exam page](https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-professional/) (read 2026-12-26). Ten areas, in NVIDIA's order. The page does not show a passing score. Its registration button was marked "Coming soon" on that date, so check that you can book before you plan an exam day.

| # | Area | Weight |
|---|------|-------:|
| 1 | LLM Architecture | 6% |
| 2 | Prompt Engineering | 13% |
| 3 | Data Preparation | 9% |
| 4 | Model Optimization | 17% |
| 5 | Fine-Tuning | 13% |
| 6 | Evaluation | 7% |
| 7 | GPU Acceleration and Optimization | 14% |
| 8 | Model Deployment | 9% |
| 9 | Production Monitoring and Reliability | 7% |
| 10 | Safety, Ethics, and Compliance | 5% |

The objectives below are shortened from NVIDIA's separate study guide, linked on the exam page (read 2026-12-26). They are clearer than the exam page, whose Fine-Tuning text is about OpenUSD and looks like a mistake. [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) covers the hands-on techniques that the topic notes leave out.

### 1. LLM Architecture (6%)

| Objective | Where to study it |
|-----------|-------------------|
| 1.1 Analyze encoder-decoder structures and their uses | "Transformer Architecture Deep Dive" in [advanced-llm-architecture.md](notes/advanced-llm-architecture.md); "Architecture Variants" in [NCA-GENL transformer architecture](../genai-llms-associate/notes/01-transformer-architecture.md) |
| 1.2 Describe transformers and self-attention | "Self-Attention Mechanism" in [NCA-GENL transformer architecture](../genai-llms-associate/notes/01-transformer-architecture.md); "Attention Variants" in [advanced-llm-architecture.md](notes/advanced-llm-architecture.md) |
| 1.3 Write code to extract embeddings from encoders and decoders | "Getting embeddings from encoders and decoders" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |
| 1.4 Implement advanced sampling techniques | "Tuning settings and proving what helped" and "Constrained decoding" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |
| 1.5 Understand output sampling in decoders | "Output Control Parameters" in [NCA-GENL prompt engineering](../genai-llms-associate/notes/02-prompt-engineering.md) |
| 1.6 Understand embeddings | [Embeddings and Vector Search](../../../learn/concepts/embeddings-and-vector-search.md) |

### 2. Prompt Engineering (13%)

| Objective | Where to study it |
|-----------|-------------------|
| 2.1 Engineer prompts, chain-of-thought and prompt learning | "Chain-of-Thought (CoT) Prompting" in [NCA-GENL prompt engineering](../genai-llms-associate/notes/02-prompt-engineering.md); "P-Tuning and Prompt Tuning" in [fine-tuning-at-scale.md](notes/fine-tuning-at-scale.md) |
| 2.2 Use zero-shot, one-shot and few-shot prompting | "Prompting Fundamentals" in [NCA-GENL prompt engineering](../genai-llms-associate/notes/02-prompt-engineering.md) |
| 2.3 Train decoders with causal language modeling | "Training objectives for encoders and decoders" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md); "Causal Language Modeling (CLM)" in [NCA-GENL transformer architecture](../genai-llms-associate/notes/01-transformer-architecture.md) |
| 2.4 Design LLM wrappers with validation and constrained decoding | "Constrained decoding" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md); [Structured Outputs](../../../learn/concepts/structured-outputs.md) |

### 3. Data Preparation (9%)

| Objective | Where to study it |
|-----------|-------------------|
| 3.1 Clean and curate data, and analyze imbalance and distributions | "NeMo Data Curator" in [nemo-framework.md](notes/nemo-framework.md); [Feature Engineering and Data Prep](../../../learn/concepts/feature-engineering-and-data-prep.md) |
| 3.2 Organize datasets and check formats | "Data Preparation for Fine-Tuning" in [fine-tuning-at-scale.md](notes/fine-tuning-at-scale.md) |
| 3.3 Select and train tokenizers, and choose vocabulary size | "Tokenization Strategies" in [advanced-llm-architecture.md](notes/advanced-llm-architecture.md); the [BPE paper summary](../../../papers/techniques/136-bpe-subword-units/summary.md) |

### 4. Model Optimization (17%)

| Objective | Where to study it |
|-----------|-------------------|
| 4.1 Apply pruning, sparsity and quantization | "Pruning and sparsity" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md); "Quantization" in [tensorrt-llm.md](notes/tensorrt-llm.md) |
| 4.2 Choose quantization strategies and measure accuracy | "Quantization choices" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md); [Quantization and Distillation](../../../learn/concepts/quantization-and-distillation.md) |
| 4.3 Implement knowledge distillation | "Knowledge distillation" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |
| 4.4 Tune hyperparameters, schedules and batch size | "Tuning settings and proving what helped" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |
| 4.5 Use advanced sampling and ablation studies | "Tuning settings and proving what helped" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |
| 4.6 Apply TensorRT, sliding-window attention and key-value caching | "Memory, attention and long inputs" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md); "KV Cache Management" in [tensorrt-llm.md](notes/tensorrt-llm.md) |
| 4.7 Train encoders with masked language modeling and next sentence prediction | "Training objectives for encoders and decoders" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |

### 5. Fine-Tuning (13%)

| Objective | Where to study it |
|-----------|-------------------|
| 5.1 Align models with SFT, RLHF, DPO or GRPO | "RLHF and Alignment" in [fine-tuning-at-scale.md](notes/fine-tuning-at-scale.md); the [GRPO paper summary](../../../papers/techniques/38-grpo/summary.md) |
| 5.2 Use contrastive loss, LoRA, adapters and P-tuning | "Contrastive loss for embeddings" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md); "LoRA (Low-Rank Adaptation)" in [fine-tuning-at-scale.md](notes/fine-tuning-at-scale.md) |
| 5.3 Implement early stopping and select metrics | "Early stopping and choosing metrics" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |
| 5.4 Mitigate hallucinations and assess fine-tuning impact | [Hallucinations](../../../learn/concepts/hallucinations.md); "Early stopping and choosing metrics" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |

### 6. Evaluation (7%)

| Objective | Where to study it |
|-----------|-------------------|
| 6.1 Analyze benchmarks, human and LLM-as-a-judge evaluations | "LLM-as-Judge Evaluation" and "Evaluation Metrics" in [evaluation-and-benchmarking.md](notes/evaluation-and-benchmarking.md) |
| 6.2 Diagnose failure modes with error analysis | [Evals for LLMs](../../../learn/concepts/evals-for-llms.md); "Step 4: look at transcripts, then change one thing" in [Evaluate an Agent End to End](../../../build/projects/evaluate-an-agent-end-to-end.md) |
| 6.3 Benchmark deployments across platforms | "Performance Benchmarking" in [evaluation-and-benchmarking.md](notes/evaluation-and-benchmarking.md) |
| 6.4 Design evaluation frameworks | "Continuous Evaluation in Production" in [evaluation-and-benchmarking.md](notes/evaluation-and-benchmarking.md); [Set Up an Eval Harness](../../../build/projects/set-up-eval-harness.md) |

### 7. GPU Acceleration and Optimization (14%)

| Objective | Where to study it |
|-----------|-------------------|
| 7.1 Configure multi-GPU and distributed training | "Distributed Training with Megatron" in [nemo-framework.md](notes/nemo-framework.md); "Distributed Fine-Tuning" in [fine-tuning-at-scale.md](notes/fine-tuning-at-scale.md) |
| 7.2 Apply mixed precision and manage batches and memory | [NCP-AII performance tuning](../ai-infrastructure-professional/notes/05-performance-tuning.md); the [Mixed Precision Training paper summary](../../../papers/techniques/143-mixed-precision-training/summary.md) |
| 7.3 Distribute attention GEMM work and use gradient accumulation | "Memory, attention and long inputs" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |
| 7.4 Find bottlenecks with CUDA profiling | "Finding GPU bottlenecks" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md); [NCP-AII performance tuning](../ai-infrastructure-professional/notes/05-performance-tuning.md) |

### 8. Model Deployment (9%)

| Objective | Where to study it |
|-----------|-------------------|
| 8.1 Analyze trade-offs between encoder, decoder and encoder-decoder models | "Dynamo and Triton" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md) |
| 8.2 Build containerized pipelines with dynamic batching and Dynamo-Triton | "Dynamo and Triton" in [model-compression-and-training-techniques.md](notes/model-compression-and-training-techniques.md); "Integration with Triton Inference Server" in [tensorrt-llm.md](notes/tensorrt-llm.md) |
| 8.3 Configure serving on Kubernetes and in Docker, with monitoring | [NCP-AIO model deployment](../ai-operations-professional/notes/02-model-deployment.md); "Production RAG Deployment" in [production-rag.md](notes/production-rag.md) |

### 9. Production Monitoring and Reliability (7%)

| Objective | Where to study it |
|-----------|-------------------|
| 9.1 Define dashboards and reliability metrics | "Metrics that matter" in [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |
| 9.2 Track logs, errors and anomalies to find root causes | "What to trace" in [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |
| 9.3 Benchmark deployed agents against earlier versions | "Evaluation: offline and online" in [LLMOps and Observability](../../../build/patterns/llmops-observability.md); "Delivery, versions and cost" in [NCP-AAI operating agents](../agentic-ai-professional/notes/06-operating-agents.md) |
| 9.4 Implement automated tuning, retraining and versioning | "Feedback that improves the agent" in [NCP-AAI operating agents](../agentic-ai-professional/notes/06-operating-agents.md) |
| 9.5 Keep live systems available, transparent and trusted | "Transparency, audit and licences" in [NCP-AAI operating agents](../agentic-ai-professional/notes/06-operating-agents.md); "Incident response for LLM features" in [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |

### 10. Safety, Ethics, and Compliance (5%)

| Objective | Where to study it |
|-----------|-------------------|
| 10.1 Apply responsible AI practices | [Responsible AI Basics](../../../safety/governance/responsible-ai-basics.md) |
| 10.2 Audit LLMs for bias and fairness | "Safety and Alignment Evaluation" in [evaluation-and-benchmarking.md](notes/evaluation-and-benchmarking.md); [Bias and Fairness Testing](../../../safety/governance/bias-and-fairness-testing.md) |
| 10.3 Configure monitoring for production LLMs | [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |
| 10.4 Implement bias detection and mitigation | "Bias Mitigation" in [NCA-GENL responsible AI](../genai-llms-associate/notes/06-ethics-responsible-ai.md); [Bias and Fairness Testing](../../../safety/governance/bias-and-fairness-testing.md) |
| 10.5 Implement guardrails | [Guardrails Architecture](../../../build/patterns/guardrails-architecture.md); "NVIDIA NeMo Guardrails" in [NCA-GENL responsible AI](../genai-llms-associate/notes/06-ethics-responsible-ai.md) |

## Key Study Areas

### NVIDIA NeMo Framework
- **Model Training:** Large-scale pretraining workflows and configurations
- **Fine-Tuning:** PEFT methods including LoRA and P-tuning with NeMo
- **Data Processing:** NeMo Data Curator for training data preparation
- **Model Customization:** Custom model architectures and training recipes
- **Distributed Training:** Multi-node, multi-GPU training orchestration

### TensorRT-LLM
- **Model Compilation:** Converting models to optimized TensorRT engines
- **Quantization:** Applying INT8/INT4/FP8 quantization for inference
- **KV Cache:** Paged attention and efficient memory management
- **Batching:** Continuous and in-flight batching for throughput
- **Custom Plugins:** Extending TensorRT-LLM with custom operations

### RAG Systems
- **Embedding Models:** Selecting and deploying embedding models
- **Vector Stores:** Integration with Milvus, FAISS, pgvector
- **Retrieval Pipeline:** Query processing, retrieval, re-ranking
- **Evaluation:** Measuring retrieval quality and answer accuracy
- **Production RAG:** Scaling RAG systems for enterprise use

### NVIDIA NIM
- **Deployment:** Containerized model serving with NIM
- **API Design:** RESTful and gRPC APIs for inference
- **Scaling:** Horizontal and vertical scaling strategies
- **Monitoring:** Performance metrics and health checks
- **Integration:** Connecting NIM with application stacks

## Hands-On Skills Required

### Model Development
- **Training large models** using NeMo Framework on multi-GPU setups
- **Fine-tuning models** with LoRA, QLoRA, and other PEFT methods
- **Evaluating models** using standard benchmarks and custom metrics
- **Data preparation** for training and fine-tuning workflows

### Inference Pipeline
- **Optimizing models** with TensorRT-LLM compilation
- **Deploying models** using NVIDIA NIM containers
- **Building RAG pipelines** with vector databases and retrieval
- **Benchmarking** throughput, latency, and accuracy

### Production Operations
- **Monitoring** inference services with metrics and alerts
- **Scaling** deployments based on traffic patterns
- **Implementing guardrails** for safe model outputs
- **Managing model versions** across environments

## Study Tips

1. **Hands-On Practice:** Use NVIDIA NGC containers and NeMo Framework extensively
2. **NVIDIA DLI Courses:** Complete Deep Learning Institute courses on generative AI
3. **Documentation:** Study NVIDIA NeMo, TensorRT-LLM, and NIM documentation
4. **Build End-to-End:** Practice building complete LLM pipelines from training to deployment
5. **Benchmark Practice:** Get comfortable with performance profiling tools
6. **Stay Current:** Follow NVIDIA AI blog and GTC conference materials
7. **Community:** Engage with NVIDIA Developer Forums
8. **Practice Questions:** Work through scenario-based problems regularly

## Quick Links
- **[NVIDIA Certification Program](https://www.nvidia.com/en-us/learn/certification/)** - Registration and exam details
- **[NVIDIA Deep Learning Institute](https://www.nvidia.com/en-us/training/)** - Official training courses
- **[NVIDIA NeMo Framework](https://docs.nvidia.com/nemo-framework/user-guide/latest/overview.html)** - Framework documentation
- **[TensorRT-LLM Documentation](https://nvidia.github.io/TensorRT-LLM/)** - Inference optimization docs
- **[NVIDIA NIM](https://docs.nvidia.com/nim/index.html)** - Inference microservices documentation
- **[NVIDIA NGC Catalog](https://catalog.ngc.nvidia.com/)** - Pre-trained models and containers

## Exam Registration

Register through:
- **The exam page linked under [Exam Blueprint](#exam-blueprint).** The exam is taken online with a remote proctor, and you need a Certiverse account to access it

## Exam Day Preparation

### Technical Setup (Online Exam)
- Stable internet connection
- Webcam and microphone
- Clean, quiet workspace
- Valid government-issued ID
- Compatible browser

### Exam Strategy
1. **Read questions carefully:** Identify which NVIDIA technology is being referenced
2. **Eliminate wrong answers:** Use process of elimination for architecture questions
3. **Flag uncertain questions:** Review flagged questions at the end
4. **Time management:** ~1.7-2 minutes per question
5. **Think production-first:** Prefer scalable, optimized solutions

### Common Question Types
- **Architecture selection:** Choosing the right model or approach for a use case
- **Optimization scenarios:** Selecting correct quantization or batching strategies
- **Pipeline design:** Building end-to-end RAG or inference pipelines
- **Troubleshooting:** Identifying bottlenecks in training or inference
- **Best practices:** NVIDIA-recommended approaches for production AI

## Career Benefits

### Job Opportunities
- AI/ML Engineer
- LLM Engineer
- Generative AI Developer
- AI Solutions Architect
- ML Platform Engineer

### Professional Development
- Industry recognition in generative AI expertise
- Foundation for advanced NVIDIA certifications
- Demonstrates proficiency with NVIDIA AI stack
- Career advancement in AI/ML roles

## Next Steps After Certification

### Advanced Certifications
- **NCP-AAI:** Agentic AI Professional for multi-agent systems
- **NCP-AII:** AI Infrastructure Professional for GPU cluster management
- **NCP-AIO:** AI Operations Professional for MLOps at scale

### Continuous Learning
- Stay updated with new NeMo Framework releases
- Follow NVIDIA GTC conference sessions
- Experiment with new model architectures
- Contribute to open-source AI projects
- Build production-grade AI applications
