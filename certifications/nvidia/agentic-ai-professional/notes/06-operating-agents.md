# Interfaces, Agent Protocols, Toolkits and Operations

**Last reviewed:** 2026-12-26

NVIDIA's study guide for NCP-AAI names 53 objectives. The first five notes and the rest of this site cover most of them. This page fills the remainder: user interfaces, agent-to-agent protocols, knowledge graphs, the NeMo Agent Toolkit, delivery pipelines, feedback loops and transparency.

## Designing an interface for an agent

An agent works for seconds or minutes and may act on the user's behalf. A plain chat box hides both facts. A good interface answers five questions:

| The user wonders | Show |
|---|---|
| What can it do? | Example tasks, and clear limits |
| What is it doing now? | Current step, streamed as it happens |
| Why did it do that? | Sources, tools used, and a short reason |
| Can I stop it? | A stop button that really stops work |
| Can I undo it? | A preview before the action, and a way back after it |

Match the amount of control to the risk:

| Action | Control |
|---|---|
| Read a document | None. Show it in the activity log |
| Draft an email | The user edits and sends |
| Change a record | Show the change, and ask for approval |
| Pay, delete, publish | Approval every time, by a person with the right to approve |

Avoid asking for everything. People who see twenty prompts an hour stop reading them. An approval request should show the exact action and its values, such as the recipient and amount, and not only "Allow tool use?".

- **Human in the loop** - a person must approve before the agent acts.
- **Human on the loop** - the agent acts by itself while a person watches and can step in.
- **Approval fatigue** - people approving without reading because they are asked too often.

## Streaming and live feedback

Streaming shows output while it is being made. For agents, stream more than text:

1. **Status events,** such as "searching orders".
2. **Tool calls and results,** in a short form.
3. **Answer text,** token by token.
4. **An end event,** which says whether it finished, failed or was stopped.

Server-sent events suit one-way output. WebSockets suit voice, or cases where the user interrupts. Two problems need planning. If an output filter must check the whole answer, you cannot also show it token by token, so check in chunks or hold back risky parts. If the connection drops, the client should be able to rejoin and get the events it missed.

- **Server-sent events** - a simple one-way stream from server to browser over HTTP, often used for model output.

## MCP and A2A

| | MCP | A2A |
|---|---|---|
| Full name | Model Context Protocol | Agent2Agent |
| Connects | An agent to tools and data | An agent to another agent |
| The other side is | A tool with a known input and output | An independent agent that plans its own work |
| Found through | The server's list of tools | An **agent card** that describes skills, address and sign-in |
| Unit of work | A tool call | A task with a state, which can take a long time |

They work together. A travel agent might use A2A to ask an airline's agent for a booking, and that agent uses MCP to reach its own database.

Treat messages from another agent as untrusted input, as you would a web page. Check who sent them, give each agent only the access it needs, and set a limit on turns and cost so two agents cannot talk forever.

- **A2A** - Agent2Agent, an open protocol for independent agents to find each other and exchange tasks.
- **Agent card** - the A2A document that describes an agent's skills, address and authentication.

**[📖 A2A protocol](https://github.com/a2aproject/A2A)** - specification and examples

## Prompt chains, logic trees and knowledge graphs

**Prompt chain:** fixed steps in order, where each output feeds the next. Add a check between steps, so an early mistake stops the chain.

**Logic tree:** the first step decides which branch to follow, as in "refund, delivery or other?". Keep the rules that must always hold in code, and use the model only for the parts that need judgement.

**Stateful orchestration:** the state is saved after each step, so work can pause for an approval or continue after a crash. Make each action safe to repeat, or a restart may send the same payment twice.

A **knowledge graph** stores facts as things and relations, such as (Pump 7) - feeds - (Tank 2). It helps when an answer needs several hops:

| Question | Better source |
|---|---|
| What does the manual say about pump noise? | Vector search |
| Which customers lose supply if Pump 7 stops? | Knowledge graph |
| Both parts in one question | Graph for the relations, then vector search for the text |

The cost is upkeep. Facts must be extracted, duplicates merged ("NVIDIA" and "Nvidia Corp."), and old relations removed. Start with vector search, and add a graph when you can show questions that it fails. If the model writes graph queries itself, give it a read-only account.

- **Prompt chaining** - splitting a task into fixed steps where each model call uses the result of the one before.
- **Knowledge graph** - facts stored as entities and relations, which suits questions that follow several links.
- **Idempotent action** - an action that has the same effect if it is repeated, so a retry is safe.

## NeMo Agent Toolkit

**This toolkit has reached end of life.** NVIDIA's repository says it no longer receives updates (read 2026-12-26). The exam's study guide still names it, so learn what it does for the exam, and do not start a new project on it.

**NeMo Agent Toolkit** is NVIDIA's open-source library for connecting, evaluating and profiling agents. It is not another agent framework to rewrite your code in. It works with LangChain, LlamaIndex, CrewAI and others, and describes a workflow in one YAML file.

I installed version 1.10.0 with `pip install "nvidia-nat[langchain]"` and validated this file. I did not run it, because that needs a model endpoint and a key:

```yaml
functions:
  clock:
    _type: current_datetime
llms:
  nim:
    _type: nim
    model_name: meta/llama-3.1-70b-instruct
    temperature: 0.0
workflow:
  _type: react_agent
  tool_names: [clock]
  llm_name: nim
```

| Command | Use |
|---|---|
| `nat validate --config_file agent.yml` | Check the file |
| `nat run --config_file agent.yml --input "What time is it?"` | One run |
| `nat serve --config_file agent.yml` | Offer it as an HTTP service |
| `nat eval --config_file eval.yml` | Score it against a dataset |
| `nat info components` | List available building blocks |

Do not rely on `nat validate` alone. I added a misspelled option, `max_stepz`, and the file was still reported as valid. Check the setting's effect in a real run.

NVIDIA names three replacements, by job:

| You used it for | NVIDIA now points to |
|---|---|
| Tracing, policy and control over runs | NeMo Relay |
| Running agents through one interface | NeMo Fabric |
| Evaluation, optimization and safety testing | NeMo Helix |

Optional packages add MCP, A2A, profiling, tracing to OpenTelemetry or Phoenix, and guardrails. The profiler shows which step uses the time and tokens, so use it before you optimize.

- **NeMo Agent Toolkit** - NVIDIA's toolkit for connecting, evaluating and profiling agents from different frameworks; named in the exam, but now at end of life.

**[📖 NeMo Agent Toolkit](https://github.com/NVIDIA/NeMo-Agent-Toolkit)** - source, end-of-life notice and migration guide

## Choosing the NVIDIA serving parts

| Need | Use |
|---|---|
| A ready container with a standard API | NIM |
| Highest speed for a supported language model on NVIDIA GPUs | TensorRT-LLM |
| Many model types in one server, or model ensembles | Triton Inference Server |
| Rules on topics, safety and flow | NeMo Guardrails |
| Evaluating and profiling the whole agent | NeMo Agent Toolkit in the exam, its replacements in new work |

For **multimodal input**, decode and resize images or audio on the GPU where you can, use a lower resolution when the detail is not needed, batch by size, and cache the features of a file that is asked about twice. Measure decoding and model time separately. The slow part is often not the model.

## Delivery, versions and cost

An agent's behaviour depends on more than code. Version all of these together: prompt, model name and version, tool definitions, retrieval index, guardrail rules, and code.

A pipeline for changes:

1. Unit tests for tools, with fake services.
2. A fixed set of evaluation tasks, run several times, because results vary between runs.
3. Safety tests, including prompt injection.
4. Compare with the current version. Block the release if quality, cost or latency is worse than the agreed limit.
5. Send a small share of traffic to the new version, and watch.
6. Go back with one switch if a limit is passed.

**Load testing.** One user request can cause ten model calls and several tool calls. Test with full tasks, not single calls, and find what breaks first: model rate limits, a tool's database, or open connections. Use queues, time limits and a cap on tasks at once.

**Cost and availability.** Use a small model for easy steps and a large one for hard steps. Cache repeated context. Scale workers on queue length, since CPU use says little about an agent that is waiting. Keep a second model or region ready, and test that the prompts work there too.

- **Canary release** - sending a small share of traffic to a new version first, and expanding only if it does well.
- **Regression gate** - an automatic check that blocks a release when results fall below the current version.

## Feedback that improves the agent

Thumbs up and down are easy to collect and hard to use. Collect feedback that says what to fix:

| Signal | What it tells you |
|---|---|
| The user edits a draft | The edit is a correct example |
| The user rejects an approval | The plan was wrong. Ask for a reason from a short list |
| The user asks the same thing again | The first answer failed |
| Handover to a person | The agent's limit, with the person's solution as an example |

Then close the loop: sort failures by cause each week, fix the most common cause, add those cases to the evaluation set, and measure again. Try prompt, tool and retrieval fixes first. Fine-tune only when many examples show the same gap that prompting does not fix.

**Automatic retraining needs a gate.** User feedback can be wrong or planted on purpose. Never let it change a live model without the same evaluation as any other release.

- **Implicit feedback** - signals from what users do, such as editing or repeating a request, rather than what they rate.

## Transparency, audit and licences

**An audit trail** should let you rebuild what happened: who asked, which versions ran, each tool call with its input and result, who approved, and when. Store it where the agent cannot change it. Remove secrets and personal data that you do not need, and set how long it is kept.

**Be careful with explanations.** The reasoning text that a model prints is not proof of how it reached the answer. Research has found that models often leave out what influenced them. For accountability, rely on recorded actions and sources. See [Reasoning Models Don't Always Say What They Think](../../../../papers/techniques/152-reasoning-models-dont-say-what-they-think/summary.md).

**Licences and rules to check:**

- The model's licence, including limits on use, on users, and on training other models with its output.
- Licences for data in the retrieval index, and for libraries.
- Privacy law, if the agent handles personal data.
- Sector rules, such as those for health or finance.
- Duties to tell people that they are talking to an AI. See [EU AI Act compliance](../../../../safety/governance/eu-ai-act-compliance.md).

- **Audit trail** - a protected record of requests, versions, tool calls and approvals that shows what an agent did and who allowed it.

## Check yourself against the objectives

You should be able to choose the right level of approval for an action; say what to stream besides text; explain when to use MCP and when A2A; pick between vector search and a knowledge graph; describe what the NeMo Agent Toolkit adds to an existing agent; list what must be versioned together; turn user edits into evaluation cases; and explain why printed reasoning is not an audit trail.
