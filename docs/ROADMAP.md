# MailPilot learning roadmap

Learn one concept at a time: problem → baseline → internals → alternatives → implementation → evaluation → production failure modes. Do not add AI where deterministic software is sufficient.

| Track | Topics | Milestone |
| --- | --- | --- |
| Foundation | Email headers, MIME, thread identity, ingestion, database modeling, deterministic rules | V0 |
| LLM fundamentals | Tokenization, token limits, context windows, messages, sampling, structured outputs, hallucination, streaming, cost and latency | V1 |
| Prompt and context | Zero/few-shot prompts, chaining, schemas, context selection, compression, budgeting, versioning, injection defense | V2 |
| Embeddings and search | Vectors, similarity, dense/sparse search, exact and approximate neighbors, HNSW, IVF, metadata filters, performance trade-offs | V3 |
| RAG | Chunking, hybrid retrieval, reranking, rewriting, multi-query and multi-hop retrieval, graph and agentic RAG, citations and evaluation | V4 |
| Agents | Tool use, planning, persistent state, memory, routing, checkpoints, execution budgets, verification, human approval | V5–V6 |
| Frameworks | Native SDK first; LangChain and LangGraph; compare CrewAI and n8n in labs | V5–V7 |
| Integrations | Incremental sync, OAuth, webhook and event delivery, Gmail, Outlook, calendar, MCP client/server, agent communication | V7 |
| Multimodal | OCR, PDFs, images, tables, vision-language models, multimodal retrieval and safe attachment parsing | V8 |
| Production | Evals, red teaming, tenancy, privacy, retries, idempotency, queuing, observability, model routing, cache, CI/CD, capacity and SLOs | V9 |
| Model labs | Traditional ML, matrices, probability, regression, trees, clustering, neural networks, CNN/RNN/LSTM and RL basics; attention, Transformers, inference, prefill/decode, KV cache, quantization, batching, SFT and LoRA on synthetic data | V10 (parallel labs) |
| FDE | User discovery, requirements, stakeholder trade-offs, deployment, user testing, feedback and impact | Throughout; V11 release |

## 21 agentic patterns

Evaluate each pattern against a real workflow or isolated learning lab:
1. Prompt chaining — classify, extract, validate.
2. Routing — choose the category workflow.
3. Parallelization — independently process messages.
4. Reflection — review extraction against evidence.
5. Tool use — search, retrieve and update authorized state.
6. Planning — decompose a goal into actions.
7. Multi-agent collaboration — compare coordinated workflows.
8. Memory management — preferences and durable work state.
9. Learning/adaptation — use explicit corrections.
10. MCP — integrate authorized external tools.
11. Goal monitoring — track open commitments.
12. Exception handling — retry and recover safely.
13. Human-in-the-loop — approve external actions.
14. Knowledge retrieval — gather relevant evidence.
15. Inter-agent communication — exchange structured results.
16. Resource-aware optimization — route models and budget work.
17. Reasoning techniques — resolve conflicts using evidence.
18. Guardrails — enforce authorization and trust boundaries.
19. Evaluation and monitoring — measure task quality.
20. Prioritization — rank pending actions.
21. Exploration and discovery — surface overlooked relationships.

Large-scale foundation-model training and GPU kernel research are outside the production scope; small educational labs cover relevant fundamentals. This roadmap is a topic-level plan, not a verified lecture-by-lecture audit of every course.
