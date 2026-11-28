# Phase 2 — Depth (Weeks 3–4)

**Weeks:** 3–4 · **Budget:** ~44 h a week, full time (six study days of ~7.5 h, Friday mocks ~5 h)
**Dates:** worked out by the planner from the start date and any skipped days — see `PLAN.md`.

---

## Why this phase

Graphs and DP, the testing and performance track (your differentiator), the AI-engineering track, and the case studies interviewers actually ask. Applications start in week 3, so the first real interviews land in week 5 and 6 while you are sharpest.

---

## How to read the tables

- `LC-<n>` is a problem from `problems.md` (all verified); the planner links it, a free alternative when it is Premium, and solution videos for *after* an attempt.
- `DS-`, `AL-`, `CS-`, `QA-`, `AI-`, `SD-`, `LD-`, `BH-`, `IC-` ids are topics from the curriculum files; the planner shows three verified lectures, practice, reading, ten interview questions and your note file for each.
- Code in **Python** by default; the C++ sessions and the LLD projects keep C++ sharp.
- **Mock interview with Claude / Codex**: open a fresh chat, ask it to act as the interviewer for that round, do it timed and out loud, and log the score in `trackers/mocks.md`.
- Friday is the mock-and-review day.

---

## Weekly breakdown

### Week 3 — NeetCode 150: tries, heap, backtracking, graphs · testing and performance · your-domain designs
**Hours: 44** | **Topics: DS-19 … DS-23, DS-26, QA-1 … QA-5, SD-26, SD-23, SD-15, SD-22, SD-14, SD-27, LD-9, IC-4, IC-5, BH-6**

| Day | Slot | Focus | Resource | Output |
|-----|------|-------|----------|--------|
| Sat | 09:00–11:30 | NeetCode 150 · Tries, Heap DS-16 (DS-27). Solve LC-208, LC-211, LC-212, LC-703, LC-1046 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sat | 12:00–13:30 | Test strategy — test pyramid, risk-based testing, what to automate (QA-1). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sat | 14:30–16:30 | Design a telemetry ingestion pipeline for 1M EDR endpoints — your home ground; go deep (SD-26). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sat | 17:00–18:00 | Testing lab QA-1 — write a full test plan for the URL shortener from last week: functional, API, load, failure | Topic lectures | `notes/qa/` note |
| Sat | 18:30–19:30 | Apply IC-4 — 10 applications to the practice tier, 3 referral asks | Topic lectures | `trackers/progress.md` applications table |
| Sun | 09:00–11:30 | NeetCode 150 · Heap and priority queue (DS-16). Solve LC-973, LC-215, LC-621, LC-355, LC-295 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sun | 12:00–13:30 | Test automation framework design — pytest fixtures and scopes, page objects, data-driven, parallel (QA-2). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sun | 14:30–16:30 | Design a metrics monitoring and alerting system (SD-23). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sun | 17:00–18:00 | Testing lab QA-2 — build a pytest skeleton for a REST API: fixtures, parametrised tests, xdist parallel run, HTML report | Topic lectures | `notes/qa/` note |
| Sun | 18:30–19:30 | Mock interview with Claude — SDET / test-design round: 'how would you test X' plus framework design (QA-1, QA-2) | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Mon | 09:00–11:30 | NeetCode 150 · Backtracking (1/2) (DS-17). Solve LC-78, LC-39, LC-46, LC-90, LC-40 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Mon | 12:00–13:30 | CI/CD and flaky tests — causes, quarantine, retries, test impact analysis (QA-3). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Mon | 14:30–16:30 | Design a chat system (SD-15). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Mon | 17:00–18:00 | Testing lab QA-3 — write a CI pipeline (Jenkinsfile or GitHub Actions) with stages, quality gates and flaky-test quarantine | Topic lectures | `notes/qa/` note |
| Mon | 18:30–19:30 | Apply IC-4 — 10 applications, follow up on referrals | Topic lectures | `trackers/progress.md` applications table |
| Tue | 09:00–11:30 | NeetCode 150 · Backtracking (2/2), Graphs DS-19 (DS-18). Solve LC-79, LC-131, LC-17, LC-51, LC-200 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Tue | 12:00–13:30 | API and contract testing — schema validation, Pact, mocks vs stubs, testing gRPC (QA-4). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Tue | 14:30–16:30 | Design a notification system (SD-22). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Tue | 17:00–18:00 | Testing lab QA-4 — consumer-driven contract test between two tiny Python services | Topic lectures | `notes/qa/` note |
| Tue | 18:30–19:30 | Mock interview with Codex — coding round in C++: two mediums from weeks 1–3 | Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Wed | 09:00–11:30 | NeetCode 150 · Graphs (1/3), BFS DS-20 (DS-19). Solve LC-133, LC-695, LC-417, LC-130, LC-994 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Wed | 12:00–13:30 | Performance and load testing — p99, open vs closed model, coordinated omission, Little's law (QA-5). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Wed | 14:30–16:30 | Design a distributed key-value store (SD-14). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Wed | 17:00–18:00 | Testing lab QA-5 — Locust (or k6) against a local service: ramp, find the knee, report p50/p95/p99 and throughput | Topic lectures | `notes/qa/` note |
| Wed | 18:30–19:30 | Apply IC-4 — 10 applications to the realistic tier | Topic lectures | `trackers/progress.md` applications table |
| Thu | 09:00–11:30 | NeetCode 150 · Graphs (2/3) — topological sort, union find DS-22 (DS-21). Solve LC-286, LC-207, LC-210, LC-684, LC-323 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Thu | 12:00–13:30 | Performance part 2 — redo your 120K events/sec story with Little's law, the bottleneck, and the USE method (QA-5). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Thu | 14:30–16:30 | Design a distributed job scheduler (SD-27). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Thu | 17:00–18:00 | LLD LD-9 Elevator system — state pattern, scheduling | Topic lectures | `notes/lld/` note |
| Thu | 18:30–19:30 | Mock interview with Claude — behavioural round, tech-lead focus (BH-6) | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 09:00–11:30 | Mock loop — coding round with Claude (2 unseen mediums, 45 min, Python), then system design round with Codex (45 min) on this week's topics | Claude / Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 12:00–13:30 | Redo cold every problem you missed or were slow on this week, no notes; add repeat misses to `trackers/weak-areas.md` | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Fri | 14:30–16:00 | Mock interview with Claude — behavioural and hiring-manager round on this week's stories | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 16:30–17:30 | Weekly review — fill `reviews/weekly/`, update `trackers/progress.md` and `trackers/weak-areas.md`, move next week's weak spots into the redo list | — | `reviews/weekly/` note |

### Week 4 — NeetCode 150: advanced graphs and DP · AI engineering · classic product designs
**Hours: 44** | **Topics: DS-25, DS-28 … DS-32, AI-1 … AI-6, SD-16, SD-19, SD-20, SD-24, SD-21, SD-18, LD-10, LD-14, IC-4, IC-5**

| Day | Slot | Focus | Resource | Output |
|-----|------|-------|----------|--------|
| Sat | 09:00–11:30 | NeetCode 150 · Graphs (3/3), Advanced graphs DS-23, MST DS-24 (DS-22). Solve LC-261, LC-127, LC-332, LC-1584, LC-743 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sat | 12:00–13:30 | LLM fundamentals — tokens, embeddings, attention, context window, temperature (AI-1). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sat | 14:30–16:30 | Design a news feed (SD-16). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sat | 17:00–18:00 | AI lab AI-6 — AI-assisted coding round practice with Codex: build a small CLI with tests in 45 min; review and correct every diff out loud | Codex | `notes/ai/` note: what the tool got wrong |
| Sat | 18:30–19:30 | Apply IC-4 — 10 applications to the realistic tier | Topic lectures | `trackers/progress.md` applications table |
| Sun | 09:00–11:30 | NeetCode 150 · Advanced graphs, 1-D DP DS-28 (DS-23). Solve LC-778, LC-269, LC-787, LC-70, LC-746 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sun | 12:00–13:30 | Retrieval augmented generation — chunking, vector search, hybrid search, reranking (AI-2). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sun | 14:30–16:30 | Design a web crawler (SD-19). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sun | 17:00–18:00 | AI lab AI-2 — build a tiny RAG over your own notes folder in Python (embeddings + top-k + answer) | Topic lectures | `notes/ai/` note |
| Sun | 18:30–19:30 | Mock interview with Claude — DP and greedy coding round, 2 mediums, Python | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Mon | 09:00–11:30 | NeetCode 150 · 1-D DP (1/2) (DS-28). Solve LC-198, LC-213, LC-5, LC-647, LC-91 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Mon | 12:00–13:30 | AI agents and tool use — function calling, agent loop, MCP, guardrails (AI-3). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Mon | 14:30–16:30 | Design file storage and sync (Dropbox / Drive) (SD-20). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Mon | 17:00–18:00 | AI lab AI-3 — a tool-calling agent with two tools; log every step | Topic lectures | `notes/ai/` note |
| Mon | 18:30–19:30 | Apply IC-4 — 10 applications, start the dream tier | Topic lectures | `trackers/progress.md` applications table |
| Tue | 09:00–11:30 | NeetCode 150 · 1-D DP (2/2), knapsack DS-30, LIS DS-32 (DS-28). Solve LC-322, LC-152, LC-139, LC-300, LC-416 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Tue | 12:00–13:30 | Evaluating and testing LLM applications — evals, LLM-as-a-judge, golden sets (AI-4). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Tue | 14:30–16:30 | Design a payment system — idempotency, ledger (SD-24). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Tue | 17:00–18:00 | AI lab AI-4 — write 10 evals for yesterday's RAG; run them, record pass rate | Topic lectures | `notes/ai/` note |
| Tue | 18:30–19:30 | Mock interview with a human on Pramp or interviewing.io — coding round | Mock platform | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Wed | 09:00–11:30 | NeetCode 150 · 2-D DP (1/2), DP on strings DS-31 (DS-29). Solve LC-62, LC-1143, LC-309, LC-518, LC-494 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Wed | 12:00–13:30 | Serving LLMs at scale — TTFT, batching, KV cache, quantisation, semantic cache (AI-5). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Wed | 14:30–16:30 | Design a proximity service (SD-21). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Wed | 17:00–18:00 | LLD LD-14 Vending machine and ATM — state pattern | Topic lectures | `notes/lld/` note |
| Wed | 18:30–19:30 | Apply IC-4 — 10 applications; reply to every recruiter within a day | Topic lectures | `trackers/progress.md` applications table |
| Thu | 09:00–11:30 | NeetCode 150 · 2-D DP (2/2) (DS-31). Solve LC-97, LC-329, LC-115, LC-72, LC-312 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Thu | 12:00–13:30 | AI-assisted software engineering — reviewing AI code, spec-driven work, your rollout story (AI-6). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Thu | 14:30–16:30 | Design search autocomplete (SD-18). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Thu | 17:00–18:00 | LLD LD-10 Game design — snake and ladder or tic-tac-toe, extensible | Topic lectures | `notes/lld/` note |
| Thu | 18:30–19:30 | Mock interview with Claude — system design: telemetry ingestion SD-26, full 45 min | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 09:00–11:30 | Mock loop — coding round with Claude (2 unseen mediums, 45 min, Python), then system design round with Codex (45 min) on this week's topics | Claude / Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 12:00–13:30 | Redo cold every problem you missed or were slow on this week, no notes; add repeat misses to `trackers/weak-areas.md` | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Fri | 14:30–16:00 | Mock interview with a human — Pramp or interviewing.io; behavioural or coding | Mock platform | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 16:30–17:30 | Weekly review — fill `reviews/weekly/`, update `trackers/progress.md` and `trackers/weak-areas.md`, move next week's weak spots into the redo list | — | `reviews/weekly/` note |

