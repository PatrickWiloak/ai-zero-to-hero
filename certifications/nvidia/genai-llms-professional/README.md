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

NVIDIA's page describes each area in a sentence or two and links a separate study guide with more detail, which is not mapped here. The page's text for Model Optimization is close to its Model Deployment text, and its Fine-Tuning text is about OpenUSD and looks like a mistake, so for those two the table goes by the area's name.

### Where to study each area

| Area | What it covers | Where to study it |
|------|----------------|-------------------|
| LLM Architecture (6%) | Core LLM structures and mechanisms | [advanced-llm-architecture.md](notes/advanced-llm-architecture.md) |
| Prompt Engineering (13%) | Adapting LLMs with prompting, chain-of-thought, domain adaptation, zero/one/few-shot learning and output control | [02-prompt-engineering.md](../genai-llms-associate/notes/02-prompt-engineering.md) in the NCA-GENL guide; [Prompt Engineering](../../../learn/concepts/prompt-engineering.md); [Structured Outputs](../../../learn/concepts/structured-outputs.md) for output control |
| Data Preparation (9%) | Cleaning, curating and organizing datasets, tokenization and vocabulary management | "Data Preparation for Fine-Tuning" in [fine-tuning-at-scale.md](notes/fine-tuning-at-scale.md); "NeMo Data Curator" in [nemo-framework.md](notes/nemo-framework.md); "Tokenization Strategies" in [advanced-llm-architecture.md](notes/advanced-llm-architecture.md) |
| Model Optimization (17%) | See the note above | "Quantization", "KV Cache Management" and "Batching Strategies" in [tensorrt-llm.md](notes/tensorrt-llm.md); [Quantization and Distillation](../../../learn/concepts/quantization-and-distillation.md) |
| Fine-Tuning (13%) | See the note above | [fine-tuning-at-scale.md](notes/fine-tuning-at-scale.md); [nemo-framework.md](notes/nemo-framework.md) |
| Evaluation (7%) | Metrics, framework design, benchmarking, error analysis and scalable evaluation | [evaluation-and-benchmarking.md](notes/evaluation-and-benchmarking.md) |
| GPU Acceleration and Optimization (14%) | Multi-GPU and distributed setups, parallelism, memory and batch optimization, and profiling | "Distributed Training with Megatron" in [nemo-framework.md](notes/nemo-framework.md); "Multi-GPU Inference" in [tensorrt-llm.md](notes/tensorrt-llm.md); profiling in [NCP-AII performance tuning](../ai-infrastructure-professional/notes/05-performance-tuning.md) |
| Model Deployment (9%) | Containerized pipelines, orchestration, efficient serving and real-time monitoring | "Integration with Triton Inference Server" in [tensorrt-llm.md](notes/tensorrt-llm.md); "Production RAG Deployment" in [production-rag.md](notes/production-rag.md); NIM in the [fact sheet](fact-sheet.md); [NCP-AIO model deployment](../ai-operations-professional/notes/02-model-deployment.md) |
| Production Monitoring and Reliability (7%) | Dashboards, reliability metrics, logs, root cause analysis, retraining and versioning | "Continuous Evaluation in Production" in [evaluation-and-benchmarking.md](notes/evaluation-and-benchmarking.md); [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |
| Safety, Ethics, and Compliance (5%) | Auditing for bias and fairness, guardrails, and monitoring for ethical compliance | "Safety and Alignment Evaluation" in [evaluation-and-benchmarking.md](notes/evaluation-and-benchmarking.md); [Bias and Fairness Testing](../../../safety/governance/bias-and-fairness-testing.md); [Guardrails Architecture](../../../build/patterns/guardrails-architecture.md) |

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
