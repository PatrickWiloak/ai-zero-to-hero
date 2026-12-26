# NVIDIA Certified Associate - Generative AI and LLMs (NCA-GENL)

## Exam Overview

The NVIDIA Certified Associate - Generative AI and LLMs (NCA-GENL) exam validates foundational knowledge of generative AI concepts, large language models (LLMs), and the NVIDIA ecosystem for building and deploying generative AI applications. This certification demonstrates understanding of transformer architectures, prompt engineering, retrieval-augmented generation, fine-tuning methods, inference optimization, and responsible AI practices.

**Exam Details:**
- **Exam Code:** NCA-GENL
- **Duration:** 60 minutes
- **Number of Questions:** 50-60 multiple choice questions
- **Question Types:** Multiple choice (single answer and multiple response)
- **Passing Score:** Not officially published
- **Cost:** $125 USD
- **Delivery:** Online proctored
- **Validity:** 2 years
- **Prerequisites:** A basic understanding of generative AI and large language models

## Exam Blueprint

From NVIDIA's [official exam page](https://www.nvidia.com/en-us/learn/certification/generative-ai-llm-associate/) (read 2026-12-04). Five areas, in NVIDIA's order. The page does not show a passing score.

| # | Area | Weight |
|---|------|-------:|
| 1 | Core Machine Learning and AI Knowledge | 30% |
| 2 | Software Development | 24% |
| 3 | Experimentation | 22% |
| 4 | Data Analysis | 14% |
| 5 | Trustworthy AI | 10% |

This guide's first six notes are organised by LLM topic (transformers, prompting, RAG, fine-tuning, serving, responsible AI), not by these areas. The seventh covers the daily work of a junior team member. The tables below map each objective, in NVIDIA's wording, to the page that covers it. Some pages are in sister guides in this collection. NVIDIA repeats some objectives in more than one area, so they appear more than once here.

### 1. Core Machine Learning and AI Knowledge (30%)

| Objective | Where to study it |
|-----------|-------------------|
| Assist in deployment and evaluation of model scalability, performance, and reliability under the supervision of senior team members. | [05-deployment-inference.md](notes/05-deployment-inference.md) (serving, batching, parallelism); "Performance Benchmarking" in [evaluation-and-benchmarking.md](../genai-llms-professional/notes/evaluation-and-benchmarking.md) |
| Awareness of the process of extracting insights from large datasets using data mining, data visualization, and similar techniques. | "Extracting insight from large datasets" in [NCA-GENM data analysis](../generative-ai-multimodal-associate/notes/02-data-analysis.md) |
| Build LLM use cases such as retrieval-augmented generation (RAG), chatbots, and summarizers. | [03-rag-vector-databases.md](notes/03-rag-vector-databases.md) (RAG); chatbots and summarizers in short in "LLM use cases" in [NCA-GENM multimodal data](../generative-ai-multimodal-associate/notes/04-multimodal-data.md) |
| Curate and embed content datasets for RAGs. | "Document Ingestion", "Chunking Strategies" and "Embedding Models" in [03-rag-vector-databases.md](notes/03-rag-vector-databases.md) |
| Familiarity with the fundamentals of machine learning (e.g., feature engineering, model comparison, cross validation). | [Feature Engineering and Data Prep](../../../learn/concepts/feature-engineering-and-data-prep.md); [Training, Validation and Overfitting](../../../learn/concepts/training-validation-and-overfitting.md) (cross-validation, metrics) |
| Familiarity with the capabilities of Python natural language packages (spaCy, NumPy, vector databases, etc.). | "Python NLP packages and vector databases" in [NCA-GENM multimodal data](../generative-ai-multimodal-associate/notes/04-multimodal-data.md); vector databases in [03-rag-vector-databases.md](notes/03-rag-vector-databases.md) |
| Read research papers (articles, conference papers, etc.) to identify emerging LLM trends and technologies. | "Reading a research paper" in [07-working-on-an-llm-team.md](notes/07-working-on-an-llm-team.md); practise with the [paper index](../../../INDEX.md) |
| Select and use models to create text embeddings. | "Embedding Models" in [03-rag-vector-databases.md](notes/03-rag-vector-databases.md); [Embeddings and Vector Search](../../../learn/concepts/embeddings-and-vector-search.md) |
| Use prompt engineering principles to create prompts to achieve desired results. | [02-prompt-engineering.md](notes/02-prompt-engineering.md) |
| Use Python packages (spaCy, NumPy, Keras, etc.) to implement specific traditional machine learning analyses. | "A small Keras model, and a fair comparison" in [07-working-on-an-llm-team.md](notes/07-working-on-an-llm-team.md); scikit-learn in [Training, Validation and Overfitting](../../../learn/concepts/training-validation-and-overfitting.md); spaCy and NumPy in [NCA-GENM multimodal data](../generative-ai-multimodal-associate/notes/04-multimodal-data.md) |

### 2. Software Development (24%)

| Objective | Where to study it |
|-----------|-------------------|
| Assist in the deployment and evaluations of model scalability, performance, and reliability under the supervision of a senior team member. | [05-deployment-inference.md](notes/05-deployment-inference.md); "Performance Benchmarking" in [evaluation-and-benchmarking.md](../genai-llms-professional/notes/evaluation-and-benchmarking.md) |
| Build LLM use cases such as RAGs, chatbots, and summarizers. | [03-rag-vector-databases.md](notes/03-rag-vector-databases.md); "LLM use cases" in [NCA-GENM multimodal data](../generative-ai-multimodal-associate/notes/04-multimodal-data.md) |
| Familiarity with the capabilities of Python natural language packages (spaCy, NumPy, vector databases, etc.). | "Python NLP packages and vector databases" in [NCA-GENM multimodal data](../generative-ai-multimodal-associate/notes/04-multimodal-data.md) |
| Identify system data, hardware, or software components required to meet user needs. | "Identify the data, hardware and software components" in [NCA-GENM multimodal data](../generative-ai-multimodal-associate/notes/04-multimodal-data.md); GPU memory sizing in "GPU Memory Requirements" in [04-fine-tuning-customization.md](notes/04-fine-tuning-customization.md) and "KV-Cache Memory Calculation" in [05-deployment-inference.md](notes/05-deployment-inference.md) |
| Monitor functioning of data collection, experiments, and other software processes. | Experiment tracking, in short, in "Monitor experiments and write supervised components" in [NCA-GENM multimodal data](../generative-ai-multimodal-associate/notes/04-multimodal-data.md); production monitoring in "Continuous Evaluation in Production" in [evaluation-and-benchmarking.md](../genai-llms-professional/notes/evaluation-and-benchmarking.md) |
| Use Python packages (spaCy, NumPy, Keras, etc.) to implement specific traditional machine learning analyses. | "A small Keras model, and a fair comparison" in [07-working-on-an-llm-team.md](notes/07-working-on-an-llm-team.md); scikit-learn in [Training, Validation and Overfitting](../../../learn/concepts/training-validation-and-overfitting.md); spaCy and NumPy in [NCA-GENM multimodal data](../generative-ai-multimodal-associate/notes/04-multimodal-data.md) |
| Write software components or scripts under the supervision of a senior team member. | "Writing a script others can trust" in [07-working-on-an-llm-team.md](notes/07-working-on-an-llm-team.md) |

### 3. Experimentation (22%)

| Objective | Where to study it |
|-----------|-------------------|
| Assist in model training and training optimization under the supervision of a senior team member. | [04-fine-tuning-customization.md](notes/04-fine-tuning-customization.md); [fine-tuning-at-scale.md](../genai-llms-professional/notes/fine-tuning-at-scale.md) |
| Assist in preparing (e.g., scraping, tokenization) large datasets for pretraining, fine-tuning, and RLHF. | Tokenization in [01-transformer-architecture.md](notes/01-transformer-architecture.md); fine-tuning and preference data formats in "Training Data Preparation" in [04-fine-tuning-customization.md](notes/04-fine-tuning-customization.md); cleaning and deduplication in "Data Preparation for Fine-Tuning" in [fine-tuning-at-scale.md](../genai-llms-professional/notes/fine-tuning-at-scale.md); "Collecting and preparing large datasets" in [07-working-on-an-llm-team.md](notes/07-working-on-an-llm-team.md) |
| Assist in the design and conduct of hardware or software tests for LLM applications. | "Performance Benchmarking" in [evaluation-and-benchmarking.md](../genai-llms-professional/notes/evaluation-and-benchmarking.md); [Evals for LLMs](../../../learn/concepts/evals-for-llms.md) |
| Assist in the evaluation of current or emerging technologies to consider factors such as cost, portability, compatibility, or usability. | Cost, latency and memory when comparing models in "Model Comparison Framework" in [evaluation-and-benchmarking.md](../genai-llms-professional/notes/evaluation-and-benchmarking.md); "Judging a new tool or technology" in [07-working-on-an-llm-team.md](notes/07-working-on-an-llm-team.md) |
| Awareness of, and/or participation in, data collection from human subjects (e.g., RLHF). | "RLHF" (collecting human preferences) in [04-fine-tuning-customization.md](notes/04-fine-tuning-customization.md); consent in "Privacy and consent" in [NCA-GENM trustworthy AI](../generative-ai-multimodal-associate/notes/07-trustworthy-ai.md) |
| Evaluate and refine existing models / benchmarking. | [evaluation-and-benchmarking.md](../genai-llms-professional/notes/evaluation-and-benchmarking.md); "Evaluation Metrics" in [04-fine-tuning-customization.md](notes/04-fine-tuning-customization.md) |
| Executes experimentation to evaluate models and pipelines. | [Evals for LLMs](../../../learn/concepts/evals-for-llms.md); RAG pipeline evaluation in "Advanced RAG Techniques" in [03-rag-vector-databases.md](notes/03-rag-vector-databases.md) |

### 4. Data Analysis (14%)

| Objective | Where to study it |
|-----------|-------------------|
| Awareness of the process of extracting insights from large datasets using data mining, data visualization, and similar techniques. | "Extracting insight from large datasets" in [NCA-GENM data analysis](../generative-ai-multimodal-associate/notes/02-data-analysis.md) |
| Compare models using statistical performance metrics, such as loss functions or proportion of explained variance. | Metrics in [Training, Validation and Overfitting](../../../learn/concepts/training-validation-and-overfitting.md) (it names R², the share of variance explained, and links to where it is explained); loss and perplexity in "Evaluation Metrics" in [evaluation-and-benchmarking.md](../genai-llms-professional/notes/evaluation-and-benchmarking.md) |
| Conduct data analysis under the supervision of a senior team member. | [NCA-GENM data analysis](../generative-ai-multimodal-associate/notes/02-data-analysis.md) |
| Create graphs, charts, or other visualizations to convey the results of data analysis using specialized software. | Choosing a chart for a question in "Graphs, charts and visualizations" in [NCA-GENM data analysis](../generative-ai-multimodal-associate/notes/02-data-analysis.md); "Making a chart that answers a question" in [07-working-on-an-llm-team.md](notes/07-working-on-an-llm-team.md) |
| Identify relationships and trends or any factors that could affect the results of research. | "Relationships, trends and confounders" in [NCA-GENM data analysis](../generative-ai-multimodal-associate/notes/02-data-analysis.md) |

### 5. Trustworthy AI (10%)

| Objective | Where to study it |
|-----------|-------------------|
| Describe the ethical principles of trustworthy AI. | "Ethical principles" in [NCA-GENM trustworthy AI](../generative-ai-multimodal-associate/notes/07-trustworthy-ai.md) (NVIDIA's four principles, NIST AI RMF); [Responsible AI Basics](../../../safety/governance/responsible-ai-basics.md) |
| Describe the balance between data privacy and the importance of data consent. | "Privacy and consent" in [NCA-GENM trustworthy AI](../generative-ai-multimodal-associate/notes/07-trustworthy-ai.md); "Privacy and Data Governance" in [06-ethics-responsible-ai.md](notes/06-ethics-responsible-ai.md); [Privacy and Data Protection with AI](../../../safety/governance/privacy-and-data-protection-with-ai.md) |
| Describe how to use NVIDIA and other technologies to improve AI trustworthiness. | "NVIDIA NeMo Guardrails" in [06-ethics-responsible-ai.md](notes/06-ethics-responsible-ai.md); "NVIDIA and other technologies that improve trustworthiness" in [NCA-GENM trustworthy AI](../generative-ai-multimodal-associate/notes/07-trustworthy-ai.md) |
| Describe how to minimize bias in AI systems. | "Bias in Large Language Models" in [06-ethics-responsible-ai.md](notes/06-ethics-responsible-ai.md); [Bias and Fairness Testing in Practice](../../../safety/governance/bias-and-fairness-testing.md) |

## Core Technologies and Tools

### NVIDIA AI Platform
- **NVIDIA NeMo Framework** - End-to-end framework for LLM training and customization
- **NVIDIA NIM** - Optimized inference microservices for deploying AI models; NIM for LLMs 2.x bundles vLLM or SGLang (one engine per image), and you choose a model profile with `list-model-profiles` and `NIM_MODEL_PROFILE`
- **TensorRT-LLM** - High-performance inference engine for LLMs
- **Triton Inference Server** - Multi-framework model serving platform
- **NVIDIA NeMo Guardrails** - Toolkit for adding safety to LLM applications
- **NVIDIA NeMo Retriever** - RAG pipeline components and embedding models
- **NVIDIA AI Enterprise** - Enterprise platform for AI development and deployment

### Key Frameworks and Libraries
- PyTorch and TensorFlow for model development
- Hugging Face Transformers for model access and fine-tuning
- LangChain and LlamaIndex for LLM application development
- FAISS for efficient similarity search
- Milvus for production vector database deployments

### Model Families to Know
- **GPT Series** - Autoregressive language models
- **LLaMA / LLaMA 2 / LLaMA 3** - Meta's open-weight LLMs
- **Mistral / Mixtral** - Efficient open-weight models with MoE
- **BERT / RoBERTa** - Encoder-only models for understanding tasks
- **T5 / FLAN-T5** - Encoder-decoder models for text-to-text tasks
- **Nemotron** - NVIDIA's own model family

## Study Approach

### Recommended Timeline: 4-6 Weeks

**Week 1-2: Foundations**
- Transformer architecture deep dive
- Attention mechanisms and tokenization
- Model families and pre-training objectives
- Hands-on: Explore models on Hugging Face

**Week 2-3: Application Techniques**
- Prompt engineering strategies and best practices
- RAG architecture and vector databases
- Document processing pipelines
- Hands-on: Build a RAG application with NVIDIA tools

**Week 3-4: Customization and Optimization**
- Fine-tuning methods (LoRA, QLoRA, PEFT)
- RLHF and alignment techniques
- Inference optimization and quantization
- Hands-on: Fine-tune a model with NeMo Framework

**Week 5-6: Ethics, Review, and Practice**
- Responsible AI practices and guardrails
- Review all domains and take practice tests
- Focus on weak areas and NVIDIA-specific tools
- Hands-on: Deploy a model with NIM and add guardrails

### Hands-on Practice Requirements

**CRITICAL:** Understanding theory is important, but hands-on experience with NVIDIA tools is essential.

**Essential Labs:**
1. Explore transformer architectures using Hugging Face models
2. Build effective prompts with different techniques (CoT, few-shot)
3. Create a RAG pipeline with vector database and embedding model
4. Fine-tune a model using LoRA with NeMo Framework
5. Deploy a model using NVIDIA NIM
6. Configure NeMo Guardrails for a chatbot application

## Common Exam Patterns

### Pattern 1: Architecture Understanding
- Questions about transformer components and their roles
- Understanding when to use encoder vs decoder models
- Attention mechanism calculations and concepts

### Pattern 2: Tool Selection
- Choosing the right NVIDIA tool for a specific task
- NIM vs TensorRT-LLM vs Triton Inference Server use cases
- NeMo Framework vs Hugging Face for different workflows

### Pattern 3: Optimization Trade-offs
- Balancing model quality vs inference speed
- Quantization impacts on accuracy
- Full fine-tuning vs PEFT method selection

### Pattern 4: RAG Design
- Chunking strategy selection for different document types
- Vector database configuration and indexing
- Retrieval quality evaluation

### Pattern 5: Responsible AI
- Identifying bias sources and mitigation strategies
- Guardrail configuration for safety
- Privacy and compliance requirements

## Exam Tips

### Question Strategy
1. **Read carefully** - identify whether the question asks about architecture, deployment, or best practices
2. **Look for keywords:**
   - "Most efficient" - quantization, batching optimization, PEFT
   - "Best quality" - full fine-tuning, larger context, careful prompt design
   - "Production ready" - NIM, Triton, monitoring, guardrails
   - "Cost effective" - LoRA/QLoRA, quantization, smaller models
   - "Safe and responsible" - NeMo Guardrails, content filtering, bias testing
3. **NVIDIA preference** - when multiple valid approaches exist, prefer NVIDIA ecosystem tools
4. **Eliminate wrong answers** - remove options that mix up concepts or use wrong terminology

### Common Pitfalls
- Confusing encoder-only (BERT) with decoder-only (GPT) model capabilities
- Mixing up LoRA and full fine-tuning resource requirements
- Not understanding the difference between NIM and TensorRT-LLM (and assuming NIM still runs TensorRT-LLM inside: that was NIM 1.x; current NIM bundles vLLM or SGLang)
- Confusing vector database indexing methods
- Overlooking the importance of chunking strategy in RAG
- Misunderstanding quantization precision trade-offs

### Time Management
- 60 minutes for 50-60 questions = approximately 1 minute per question
- Flag uncertain questions and return later
- Don't spend more than 90 seconds on any question initially
- Leave 10 minutes for review of flagged questions

## Study Resources

### Official NVIDIA Resources
- **[NVIDIA Certification Page](https://www.nvidia.com/en-us/learn/certification/)** - Registration and official details
- **[NVIDIA Deep Learning Institute (DLI)](https://www.nvidia.com/en-us/training/)** - Official training courses
- **[NeMo Framework Documentation](https://docs.nvidia.com/nemo-framework/user-guide/latest/index.html)** - NeMo guides and tutorials
- **[NVIDIA NIM Documentation](https://docs.nvidia.com/nim/index.html)** - NIM deployment guides
- **[TensorRT-LLM Documentation](https://nvidia.github.io/TensorRT-LLM/)** - Inference optimization

### Recommended Learning Path
1. **NVIDIA DLI - Generative AI Explained** - Foundation course
2. **NVIDIA DLI - Building RAG Agents with LLMs** - RAG deep dive
3. **NVIDIA DLI - Prompt Engineering with LLMs** - Prompt techniques
4. **Hugging Face NLP Course** - Transformer fundamentals
5. **Practice with NVIDIA AI Playground** - Hands-on model interaction

### Community and Additional Resources
- **[NVIDIA Developer Forums](https://forums.developer.nvidia.com/)** - Technical community
- **[NVIDIA Technical Blog](https://developer.nvidia.com/blog/)** - Latest AI research and tutorials
- **[Hugging Face Documentation](https://huggingface.co/docs)** - Model and library references
- **[LangChain Documentation](https://python.langchain.com/docs/get_started/introduction)** - LLM application framework

## Next Steps After Certification

### Career Benefits
- Validates generative AI expertise with industry-recognized credential
- Demonstrates proficiency with NVIDIA AI tools and ecosystem
- Opens doors to AI engineer, ML engineer, and AI solutions architect roles
- Foundation for advanced NVIDIA certifications

### Advanced Certifications
- **NVIDIA-Certified Associate - Generative AI Multimodal (NCA-GENM)** - Expand into vision, audio, and cross-modal AI
- **NVIDIA Certified Associate - AI Infrastructure and Operations** - Infrastructure focus
- **NVIDIA Certified Professional certifications** - Advanced specializations

### Continuous Learning
- Stay updated with NVIDIA GTC conference announcements
- Follow NVIDIA AI blog for new model and tool releases
- Explore new model architectures as they emerge
- Build real-world generative AI applications
- Contribute to open-source AI projects

---

**Good luck with your NVIDIA Certified Associate - Generative AI and LLMs certification!**

Remember: This exam tests your understanding of both foundational AI concepts and the NVIDIA ecosystem. Focus on understanding how components work together, not just individual definitions. Hands-on experience with NeMo, NIM, and TensorRT-LLM will give you a significant advantage on exam day.
