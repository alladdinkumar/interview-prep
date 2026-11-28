# Core CS, Testing and Performance, AI Engineering Curriculum

**Weeks 1–6.** These three areas are what separate a Tech Lead candidate with an SDET and
performance background from a generic LeetCode grinder. Core CS is asked as rapid-fire
"explain it in five minutes" questions in backend loops. Testing and performance is the
spine of SDET and performance-lead loops, and a strong differentiator in SWE loops.
AI engineering is the 2026 addition: interviewers now ask how you would build, test and
serve an LLM feature, and some companies run an AI-assisted coding round.

**Output of every topic:** a note you could teach from in five minutes, and spoken answers
to the ten questions under the topic.

---

## Topics

| # | Topic | Week | Note file | Tag |
|---|-------|------|-----------|-----|
| CS-1 | Processes and threads — process vs thread, context switching, CPU scheduling, system calls, user mode and kernel mode | 1 | `notes/core/cs-01-processes-threads.md` | core |
| CS-2 | Memory management — virtual memory, paging, page faults, TLB, stack vs heap, memory leaks | 1 | `notes/core/cs-02-memory.md` | core |
| CS-3 | Synchronization and deadlocks — race condition, mutex, semaphore, condition variable, deadlock conditions, producer consumer | 1 | `notes/core/cs-03-synchronization.md` | core |
| CS-4 | Python internals and concurrency — GIL, threading vs multiprocessing, asyncio event loop, generators, how lists and dicts work | 1 | `notes/core/cs-04-python-concurrency.md` | core |
| CS-5 | Modern C++ essentials — RAII, smart pointers, move semantics, virtual functions and vtable, std::thread and atomics | 1 | `notes/core/cs-05-modern-cpp.md` | core |
| CS-6 | TCP/IP and TLS — TCP three way handshake, flow and congestion control, TCP vs UDP, TLS handshake, mTLS and certificates | 2 | `notes/core/cs-06-tcp-tls.md` | core |
| CS-7 | HTTP and gRPC — HTTP/1.1 vs HTTP/2 vs HTTP/3, multiplexing, protocol buffers, gRPC streaming, REST vs gRPC | 2 | `notes/core/cs-07-http-grpc.md` | core |
| CS-8 | Linux for engineers — file descriptors, epoll and I/O multiplexing, signals, cgroups and namespaces, debugging with strace and perf | 2 | `notes/core/cs-08-linux.md` | core |
| CS-9 | SQL and database internals — joins, group by, window functions, indexes, ACID, isolation levels, MVCC | 2 | `notes/core/cs-09-sql-db-internals.md` | core |
| QA-1 | Test strategy — test pyramid, unit integration and end to end tests, shift left, risk based testing, what to automate | 3 | `notes/qa/qa-01-test-strategy.md` | testing |
| QA-2 | Test automation framework design — pytest fixtures, page object model, data driven tests, parallel runs, reporting | 3 | `notes/qa/qa-02-framework-design.md` | testing |
| QA-3 | CI/CD and flaky tests — Jenkins pipelines, causes of flaky tests, retries and quarantine, test parallelism, test impact analysis | 3 | `notes/qa/qa-03-ci-flaky-tests.md` | testing |
| QA-4 | API and contract testing — REST API testing, schema validation, contract testing with Pact, mocking and stubbing, testing gRPC services | 3 | `notes/qa/qa-04-api-contract-testing.md` | testing |
| QA-5 | Performance and load testing — load, stress, soak and spike tests, latency percentiles p99, throughput, open vs closed workload model, coordinated omission, Locust and k6 | 3 | `notes/qa/qa-05-performance-testing.md` | testing |
| QA-6 | Docker and Kubernetes — containers vs virtual machines, pods, deployments, services, liveness and readiness probes, autoscaling | 2 | `notes/qa/qa-06-docker-kubernetes.md` | testing |
| AI-1 | LLM fundamentals — tokens, embeddings, transformer attention, context window, temperature, hallucination | 4 | `notes/ai/ai-01-llm-fundamentals.md` | ai |
| AI-2 | Retrieval augmented generation — chunking, embeddings, vector database, hybrid search, reranking | 4 | `notes/ai/ai-02-rag.md` | ai |
| AI-3 | AI agents and tool use — function calling, agent loop, Model Context Protocol, guardrails, multi agent systems | 4 | `notes/ai/ai-03-agents-tools.md` | ai |
| AI-4 | Evaluating and testing LLM applications — evals, LLM as a judge, golden datasets, prompt regression testing, hallucination detection | 4 | `notes/ai/ai-04-llm-evals.md` | ai |
| AI-5 | Serving LLMs at scale — inference latency, batching, KV cache, quantization, GPU cost, semantic caching | 4 | `notes/ai/ai-05-llm-serving.md` | ai |
| AI-6 | AI-assisted software engineering — coding agents, prompting for code, reviewing AI generated code, spec driven development, the AI-assisted coding round | 4 | `notes/ai/ai-06-ai-assisted-coding.md` | ai |
