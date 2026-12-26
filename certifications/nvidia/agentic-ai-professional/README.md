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

NVIDIA's page describes each area in one sentence and links a separate study guide with more detail, which is not mapped here. This guide's five notes are organised by topic (architectures, tools, multi-agent systems, NIM, guardrails), so the table below matches each area to the pages that help with it.

### Where to study each area

| Area | What it covers | Where to study it |
|------|----------------|-------------------|
| Agent Architecture and Design (15%) | How agents are structured, interact, reason and communicate | [01-agentic-architectures.md](notes/01-agentic-architectures.md); [03-multi-agent-systems.md](notes/03-multi-agent-systems.md); [Agent Architectures](../../../build/patterns/agent-architectures.md) |
| Agent Development (15%) | Building, integrating and enhancing agents | [02-tool-use-function-calling.md](notes/02-tool-use-function-calling.md); "Integration with Agent Frameworks" in [04-nim-microservices.md](notes/04-nim-microservices.md); [Build a Coding Agent Loop](../../../build/projects/build-a-coding-agent-loop.md) |
| Evaluation and Tuning (13%) | Measuring, comparing and optimizing agent performance | "Testing Strategies" in [05-safety-guardrails.md](notes/05-safety-guardrails.md); [Evaluate an Agent End to End](../../../build/projects/evaluate-an-agent-end-to-end.md); [Evals for LLMs](../../../learn/concepts/evals-for-llms.md) |
| Deployment and Scaling (13%) | Putting agentic systems into operation and scaling them | "Deployment Options" and "Scaling Configuration" in [04-nim-microservices.md](notes/04-nim-microservices.md); [Cost and Latency Control](../../../build/patterns/cost-and-latency-control.md) |
| Cognition, Planning, and Memory (10%) | Reasoning strategies, decision-making and memory management | "Memory Systems" and the planning patterns in [01-agentic-architectures.md](notes/01-agentic-architectures.md); [Memory for Agents](../../../learn/concepts/memory-for-agents.md) |
| Knowledge Integration and Data Handling (10%) | Bringing in external knowledge and handling different data types | [RAG Explained](../../../learn/concepts/rag-explained.md); [production-rag.md](../genai-llms-professional/notes/production-rag.md) in the NCP-GENL guide; [Multimodal Models](../../../learn/concepts/multimodal-models.md) |
| NVIDIA Platform Implementation (7%) | Using NVIDIA hardware and software for agentic systems | [04-nim-microservices.md](notes/04-nim-microservices.md); NeMo Guardrails in [05-safety-guardrails.md](notes/05-safety-guardrails.md) |
| Run, Monitor, and Maintain (7%) | Operating, monitoring and maintaining agents after deployment | "Production Monitoring" in [05-safety-guardrails.md](notes/05-safety-guardrails.md); [LLMOps and Observability](../../../build/patterns/llmops-observability.md) |
| Safety, Ethics, and Compliance (5%) | Responsible operation, ethical standards, and legal and regulatory rules | [05-safety-guardrails.md](notes/05-safety-guardrails.md); [Agent and Tool Security](../../../safety/security/agent-security.md); [Responsible AI Basics](../../../safety/governance/responsible-ai-basics.md) |
| Human-AI Interaction and Oversight (5%) | Systems that let people oversee and work with agents | "Tool Call Safety" (human approval) in [05-safety-guardrails.md](notes/05-safety-guardrails.md); "human-in-the-loop checkpoints" in [Agent Architectures](../../../build/patterns/agent-architectures.md). Interface design is not yet covered in this guide |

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
