# NVIDIA Certified Professional - Agentic AI (NCP-AAI)

## Exam Overview

The NVIDIA Certified Professional - Agentic AI certification validates your ability to design, build, and deploy agentic AI systems that can reason, plan, use tools, and collaborate through multi-agent orchestration. This certification covers NVIDIA NIM microservices, NeMo Guardrails, and production patterns for autonomous AI agents.

- **Exam Code:** NCP-AAI
- **Exam Duration:** 120 minutes
- **Number of Questions:** 60-70 questions
- **Exam Format:** Multiple choice
- **Cost:** $200 USD
- **Validity:** 2 years
- **Prerequisites:** 1-2 years of experience in AI/ML roles and hands-on work with production-level agentic AI projects

## Exam Blueprint

From NVIDIA's [official exam page](https://www.nvidia.com/en-us/learn/certification/agentic-ai-professional/) (read 2026-12-26). Ten areas, in NVIDIA's order. The page does not show a passing score. Its registration button was marked "Coming soon" on that date, so check that you can book before you plan an exam day.

| # | Area | Weight |
|---|------|-------:|
| 1 | Agent Architecture and Design | 15% |
| 2 | Agent Development | 15% |
| 3 | Evaluation and Tuning | 13% |
| 4 | Deployment and Scaling | 13% |
| 5 | Cognition, Planning, and Memory | 10% |
| 6 | Knowledge Integration and Data Handling | 10% |
| 7 | NVIDIA Platform Implementation | 7% |
| 8 | Run, Monitor, and Maintain | 7% |
| 9 | Safety, Ethics, and Compliance | 5% |
| 10 | Human-AI Interaction and Oversight | 5% |

The objectives below are shortened from NVIDIA's separate study guide, linked on the exam page (read 2026-12-26). The study guide gives Deployment and Scaling 5% where the exam page says 13%. Only 13% makes the total 100%, so this guide uses it. If you are short of time, start with [06-operating-agents.md](notes/06-operating-agents.md) for the parts that the topic notes leave out.

### 1. Agent Architecture and Design (15%)

| Objective | Where to study it |
|-----------|-------------------|
| 1.1 Design user interfaces for human-agent interaction | "Designing an interface for an agent" in [06-operating-agents.md](notes/06-operating-agents.md) |
| 1.2 Implement reasoning and action frameworks such as ReAct | "ReAct (Reasoning + Acting)" in [01-agentic-architectures.md](notes/01-agentic-architectures.md); "Pattern 1: the tool loop (ReAct)" in [Agent Architectures](../../../build/patterns/agent-architectures.md) |
| 1.3 Configure agent-to-agent communication protocols | "MCP and A2A" in [06-operating-agents.md](notes/06-operating-agents.md); "Communication Patterns" in [03-multi-agent-systems.md](notes/03-multi-agent-systems.md) |
| 1.4 Manage short-term and long-term memory | "Memory Systems" in [01-agentic-architectures.md](notes/01-agentic-architectures.md); [Memory for Agents](../../../learn/concepts/memory-for-agents.md) |
| 1.5 Orchestrate multi-agent workflows | "Orchestration Patterns" in [03-multi-agent-systems.md](notes/03-multi-agent-systems.md) |
| 1.6 Apply logic trees, prompt chains and stateful orchestration | "Prompt chains, logic trees and knowledge graphs" in [06-operating-agents.md](notes/06-operating-agents.md); "State Management" in [01-agentic-architectures.md](notes/01-agentic-architectures.md) |
| 1.7 Integrate knowledge graphs | "Prompt chains, logic trees and knowledge graphs" in [06-operating-agents.md](notes/06-operating-agents.md); the [GraphRAG paper summary](../../../papers/techniques/60-graph-rag/summary.md) |
| 1.8 Keep the architecture adaptable and scalable | "Design Considerations" in [03-multi-agent-systems.md](notes/03-multi-agent-systems.md); "Architecture Selection Guide" in [01-agentic-architectures.md](notes/01-agentic-architectures.md) |

### 2. Agent Development (15%)

| Objective | Where to study it |
|-----------|-------------------|
| 2.1 Engineer prompts and dynamic prompt chains | [Prompt Engineering](../../../learn/concepts/prompt-engineering.md); "Prompt chains, logic trees and knowledge graphs" in [06-operating-agents.md](notes/06-operating-agents.md) |
| 2.2 Integrate generative and multimodal models | [Multimodal Models](../../../learn/concepts/multimodal-models.md); [Speech AI](../../../learn/concepts/speech-ai-asr-and-tts.md) |
| 2.3 Build and connect custom tools, APIs and functions | "Custom Tool Development" in [02-tool-use-function-calling.md](notes/02-tool-use-function-calling.md); [MCP Explained](../../../learn/concepts/mcp-explained.md) |
| 2.4 Implement error handling | "Error Handling" in [02-tool-use-function-calling.md](notes/02-tool-use-function-calling.md) |
| 2.5 Develop conversation flows with streaming and feedback | "Streaming and live feedback" in [06-operating-agents.md](notes/06-operating-agents.md); "Dialog Rails" in [05-safety-guardrails.md](notes/05-safety-guardrails.md) |
| 2.6 Evaluate and refine decision-making strategies | [Evaluate an Agent End to End](../../../build/projects/evaluate-an-agent-end-to-end.md); "Reflexion" in [01-agentic-architectures.md](notes/01-agentic-architectures.md) |

### 3. Evaluation and Tuning (13%)

| Objective | Where to study it |
|-----------|-------------------|
| 3.1 Implement evaluation pipelines and task benchmarks | "Step 2: the harness" in [Evaluate an Agent End to End](../../../build/projects/evaluate-an-agent-end-to-end.md); [Evals for LLMs](../../../learn/concepts/evals-for-llms.md) |
| 3.2 Compare agent performance across tasks and datasets | "Step 3: run and read the report" in [Evaluate an Agent End to End](../../../build/projects/evaluate-an-agent-end-to-end.md) |
| 3.3 Collect and integrate structured user feedback | "Feedback that improves the agent" in [06-operating-agents.md](notes/06-operating-agents.md) |
| 3.4 Tune parameters for accuracy and latency | "Latency Optimization" in [04-nim-microservices.md](notes/04-nim-microservices.md); [Cost and Latency Control](../../../build/patterns/cost-and-latency-control.md) |
| 3.5 Analyze results to guide optimization | "Step 4: look at transcripts, then change one thing" in [Evaluate an Agent End to End](../../../build/projects/evaluate-an-agent-end-to-end.md) |

### 4. Deployment and Scaling (13%)

| Objective | Where to study it |
|-----------|-------------------|
| 4.1 Deploy and orchestrate multi-agent systems in production | "Deployment Options" in [04-nim-microservices.md](notes/04-nim-microservices.md); "Failure Handling" in [03-multi-agent-systems.md](notes/03-multi-agent-systems.md) |
| 4.2 Apply MLOps practices for CI/CD, monitoring and governance | "Delivery, versions and cost" in [06-operating-agents.md](notes/06-operating-agents.md); "The LLMOps lifecycle" in [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |
| 4.3 Profile performance and reliability under load | "Delivery, versions and cost" in [06-operating-agents.md](notes/06-operating-agents.md); "Performance Benchmarking" in [evaluation-and-benchmarking.md](../genai-llms-professional/notes/evaluation-and-benchmarking.md) |
| 4.4 Scale with containers and load balancing | "Scaling Configuration" in [04-nim-microservices.md](notes/04-nim-microservices.md); [NCP-AIO model deployment](../ai-operations-professional/notes/02-model-deployment.md) |
| 4.5 Optimize cost while keeping high availability | "Delivery, versions and cost" in [06-operating-agents.md](notes/06-operating-agents.md); [Cost and Latency Control](../../../build/patterns/cost-and-latency-control.md) |

### 5. Cognition, Planning, and Memory (10%)

| Objective | Where to study it |
|-----------|-------------------|
| 5.1 Implement short- and long-term memory | "Memory Systems" in [01-agentic-architectures.md](notes/01-agentic-architectures.md); "The four layers" in [Memory for Agents](../../../learn/concepts/memory-for-agents.md) |
| 5.2 Apply chain-of-thought and task decomposition | "Plan-and-Execute" in [01-agentic-architectures.md](notes/01-agentic-architectures.md); the [Chain-of-Thought paper summary](../../../papers/techniques/09-chain-of-thought/summary.md) |
| 5.3 Engineer planning strategies | "Plan-and-Execute" in [01-agentic-architectures.md](notes/01-agentic-architectures.md); "Pattern 2: planner-executor" in [Agent Architectures](../../../build/patterns/agent-architectures.md) |
| 5.4 Manage stateful orchestration | "State Management" in [01-agentic-architectures.md](notes/01-agentic-architectures.md); "Shared Memory and Knowledge" in [03-multi-agent-systems.md](notes/03-multi-agent-systems.md) |
| 5.5 Adapt reasoning from experience and feedback | "Reflexion" and "Episodic Memory" in [01-agentic-architectures.md](notes/01-agentic-architectures.md); "Feedback that improves the agent" in [06-operating-agents.md](notes/06-operating-agents.md) |

### 6. Knowledge Integration and Data Handling (10%)

| Objective | Where to study it |
|-----------|-------------------|
| 6.1 Implement retrieval pipelines | [RAG Explained](../../../learn/concepts/rag-explained.md); "Retrieval Optimization" in [production-rag.md](../genai-llms-professional/notes/production-rag.md) |
| 6.2 Configure and optimize vector databases | "Vector Databases" in [production-rag.md](../genai-llms-professional/notes/production-rag.md); [Embeddings and Vector Search](../../../learn/concepts/embeddings-and-vector-search.md) |
| 6.3 Build ETL pipelines for enterprise data | "Document Ingestion" in [NCA-GENL RAG](../genai-llms-associate/notes/03-rag-vector-databases.md); [Build a RAG Pipeline](../../../build/projects/build-rag-pipeline.md) |
| 6.4 Check, augment and preprocess data | "Collecting and preparing large datasets" in [NCA-GENL team skills](../genai-llms-associate/notes/07-working-on-an-llm-team.md); [Feature Engineering and Data Prep](../../../learn/concepts/feature-engineering-and-data-prep.md) |
| 6.5 Reason over structured and unstructured knowledge in real time | "Prompt chains, logic trees and knowledge graphs" in [06-operating-agents.md](notes/06-operating-agents.md); [Advanced RAG Patterns](../../../build/patterns/advanced-rag-patterns.md) |

### 7. NVIDIA Platform Implementation (7%)

| Objective | Where to study it |
|-----------|-------------------|
| 7.1 Integrate NeMo Guardrails | "NeMo Guardrails Overview" in [05-safety-guardrails.md](notes/05-safety-guardrails.md) |
| 7.2 Deploy NIM microservices | "Deployment Options" in [04-nim-microservices.md](notes/04-nim-microservices.md) |
| 7.3 Optimize workflows with NeMo Agent Toolkit | "NeMo Agent Toolkit" in [06-operating-agents.md](notes/06-operating-agents.md) (NVIDIA has ended this project, but the study guide still lists it) |
| 7.4 Use TensorRT-LLM and Triton to cut latency | "Choosing the NVIDIA serving parts" in [06-operating-agents.md](notes/06-operating-agents.md); [tensorrt-llm.md](../genai-llms-professional/notes/tensorrt-llm.md) |
| 7.5 Manage multimodal input pipelines on NVIDIA hardware | "Choosing the NVIDIA serving parts" in [06-operating-agents.md](notes/06-operating-agents.md) (in short); [NCA-GENM multimodal data](../generative-ai-multimodal-associate/notes/04-multimodal-data.md) |

### 8. Run, Monitor, and Maintain (7%)

| Objective | Where to study it |
|-----------|-------------------|
| 8.1 Define dashboards and reliability metrics | "Observability Metrics" in [05-safety-guardrails.md](notes/05-safety-guardrails.md); "Metrics that matter" in [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |
| 8.2 Track logs, errors and anomalies to find root causes | "Logging" in [05-safety-guardrails.md](notes/05-safety-guardrails.md); "What to trace" in [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |
| 8.3 Benchmark deployed agents against earlier versions | "Delivery, versions and cost" in [06-operating-agents.md](notes/06-operating-agents.md); "Evaluation: offline and online" in [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |
| 8.4 Implement automated tuning, retraining and versioning | "Feedback that improves the agent" and "Delivery, versions and cost" in [06-operating-agents.md](notes/06-operating-agents.md) |
| 8.5 Keep live systems available, transparent and trusted | "Transparency, audit and licences" in [06-operating-agents.md](notes/06-operating-agents.md); "Circuit Breaker Pattern" in [02-tool-use-function-calling.md](notes/02-tool-use-function-calling.md) |

### 9. Safety, Ethics, and Compliance (5%)

| Objective | Where to study it |
|-----------|-------------------|
| 9.1 Design system security and audit trails | "Transparency, audit and licences" in [06-operating-agents.md](notes/06-operating-agents.md); [Agent and Tool Security](../../../safety/security/agent-security.md) |
| 9.2 Integrate compliance guardrails | "Guardrail Types" in [05-safety-guardrails.md](notes/05-safety-guardrails.md); [Privacy and Data Protection with AI](../../../safety/governance/privacy-and-data-protection-with-ai.md) |
| 9.3 Mitigate bias and toxicity | "Output Rails" in [05-safety-guardrails.md](notes/05-safety-guardrails.md); [Bias and Fairness Testing](../../../safety/governance/bias-and-fairness-testing.md) |
| 9.4 Deploy layered safety frameworks | "The layers" in [Guardrails Architecture](../../../build/patterns/guardrails-architecture.md); "Agent Safety Patterns" in [05-safety-guardrails.md](notes/05-safety-guardrails.md) |
| 9.5 Comply with licensing and regulation | "Transparency, audit and licences" in [06-operating-agents.md](notes/06-operating-agents.md); [Copyright, Training Data and Licenses](../../../safety/governance/ai-copyright-training-data-and-licenses.md) |

### 10. Human-AI Interaction and Oversight (5%)

| Objective | Where to study it |
|-----------|-------------------|
| 10.1 Build interfaces with the user in the loop | "Designing an interface for an agent" in [06-operating-agents.md](notes/06-operating-agents.md) |
| 10.2 Design structured feedback loops | "Feedback that improves the agent" in [06-operating-agents.md](notes/06-operating-agents.md) |
| 10.3 Implement transparency mechanisms | "Transparency, audit and licences" in [06-operating-agents.md](notes/06-operating-agents.md) |
| 10.4 Enable human oversight and intervention | "Pattern 6: human-in-the-loop checkpoints" in [Agent Architectures](../../../build/patterns/agent-architectures.md); "Tool Call Safety" in [05-safety-guardrails.md](notes/05-safety-guardrails.md) |

## Key Study Areas

### Agent Design Patterns
- **ReAct:** Reasoning + Acting in interleaved steps
- **Plan-and-Execute:** Generate plan first, then execute steps
- **Reflexion:** Self-reflect on failures to improve future attempts
- **Tool-augmented generation:** Integrate external tools into generation
- **Multi-agent debate:** Multiple agents discuss to reach better answers

### NVIDIA Agent Stack
- **NIM Microservices:** Optimized LLM inference for agent backends
- **NeMo Guardrails:** Safety and control for agent behaviors
- **LangChain/LlamaIndex Integration:** Framework connectors
- **NVIDIA AI Enterprise:** Enterprise deployment platform
- **Build.nvidia.com:** API access to NVIDIA models

### Multi-Agent Systems
- **Agent roles:** Specialized agents for different tasks
- **Communication protocols:** Message passing between agents
- **Orchestration patterns:** Sequential, parallel, hierarchical
- **Conflict resolution:** Handling disagreements between agents
- **Shared memory:** Collaborative knowledge management

### Production Deployment
- **Scaling strategies:** Handle concurrent agent sessions
- **Cost management:** Optimize token usage and API calls
- **Monitoring:** Track agent behavior, tool usage, success rates
- **Safety:** Prevent harmful actions and cascading failures
- **Testing:** Automated testing of agent workflows

## Hands-On Skills Required

### Agent Development
- **Building agents** with tool-calling capabilities
- **Implementing** ReAct and Plan-and-Execute patterns
- **Designing** multi-agent orchestration systems
- **Testing** agent behaviors with various scenarios

### Infrastructure
- **Deploying** NIM microservices for agent backends
- **Configuring** NeMo Guardrails for safety
- **Scaling** agent infrastructure on Kubernetes
- **Monitoring** agent performance and quality

### Integration
- **Connecting** agents to external APIs and databases
- **Implementing** function calling schemas
- **Building** custom tools for specialized tasks
- **Managing** agent state and memory

## Study Tips

1. **Build Agents:** Hands-on experience building agents with different patterns
2. **NVIDIA DLI Courses:** Complete courses on agentic AI development
3. **Documentation:** Study NIM and NeMo Guardrails documentation
4. **Multi-Agent Practice:** Build systems with multiple collaborating agents
5. **Safety Focus:** Understand guardrails well, but keep it in proportion: Safety, Ethics, and Compliance is 5% of the exam
6. **Production Thinking:** Always consider scalability and reliability
7. **Tool Integration:** Practice building custom tools and function calling
8. **Stay Current:** Agentic AI is rapidly evolving - follow NVIDIA blogs

## Quick Links
- **[NVIDIA Certification Program](https://www.nvidia.com/en-us/learn/certification/)** - Registration and exam details
- **[NVIDIA Deep Learning Institute](https://www.nvidia.com/en-us/training/)** - Official training courses
- **[NVIDIA NIM](https://docs.nvidia.com/nim/index.html)** - Inference microservices documentation
- **[NeMo Guardrails](https://docs.nvidia.com/nemo/guardrails/latest/index.html)** - Guardrails framework
- **[NeMo Guardrails GitHub](https://github.com/NVIDIA/NeMo-Guardrails)** - Open-source guardrails toolkit
- **[NVIDIA Build](https://build.nvidia.com/)** - API access to NVIDIA AI models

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
1. **Read questions carefully:** Identify the agent pattern being described
2. **Eliminate wrong answers:** Focus on NVIDIA-specific solutions
3. **Flag uncertain questions:** Review flagged questions at the end
4. **Time management:** ~1.7-2 minutes per question
5. **Think safety-first:** Consider guardrails and failure modes

### Common Question Types
- **Architecture design:** Choosing the right agent pattern for a use case
- **Tool integration:** Implementing function calling and tool orchestration
- **Safety scenarios:** Applying guardrails to prevent harmful agent behavior
- **Multi-agent design:** Orchestrating multiple specialized agents
- **Production deployment:** Scaling and monitoring agent systems

## Career Benefits

### Job Opportunities
- AI Agent Developer
- AI Solutions Architect
- Conversational AI Engineer
- AI Platform Engineer
- Autonomous Systems Developer

### Professional Development
- Cutting-edge credential in rapidly growing field
- Demonstrates proficiency with NVIDIA agentic AI stack
- Foundation for advanced AI system design roles
- Industry recognition in autonomous AI systems

## Next Steps After Certification

### Related Certifications
- **NCP-GENL:** Generative AI & LLMs for deeper model understanding
- **NCP-AII:** AI Infrastructure for production GPU management
- **NCP-AIO:** AI Operations for MLOps at scale

### Continuous Learning
- Experiment with new agent architectures and patterns
- Follow NVIDIA GTC sessions on agentic AI
- Contribute to open-source agent frameworks
- Build production-grade agent applications
- Stay updated with NIM and Guardrails releases
