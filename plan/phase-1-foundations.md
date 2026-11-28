# Phase 1 — Foundations (Weeks 1–2)

**Weeks:** 1–2 · **Budget:** ~44 h a week, full time (six study days of ~7.5 h, Friday mocks ~5 h)
**Dates:** worked out by the planner from the start date and any skipped days — see `PLAN.md`.

---

## Why this phase

Every core pattern up to graphs, the OS/networking/Python/C++ fundamentals, the design building blocks, and your stories. By the end of week 2 you should explain any core-CS topic in five minutes and design a URL shortener without notes.

---

## How to read the tables

- `LC-<n>` is a problem from `problems.md` (all verified); the planner links it, a free alternative when it is Premium, and solution videos for *after* an attempt.
- `DS-`, `AL-`, `CS-`, `QA-`, `AI-`, `SD-`, `LD-`, `BH-`, `IC-` ids are topics from the curriculum files; the planner shows three verified lectures, practice, reading, ten interview questions and your note file for each.
- Code in **Python** by default; the C++ sessions and the LLD projects keep C++ sharp.
- **Mock interview with Claude / Codex**: open a fresh chat, ask it to act as the interviewer for that round, do it timed and out loud, and log the score in `trackers/mocks.md`.
- Friday is the mock-and-review day.

---

## Weekly breakdown

### Week 1 — NeetCode 150: arrays → binary search · OS and concurrency · design fundamentals
**Hours: 44** | **Topics: IC-7, DS-3, DS-5, DS-6, DS-8, DS-7, DS-10, CS-1 … CS-5, SD-1 … SD-6, LD-1 … LD-6, BH-2, BH-5, BH-6, IC-4**

| Day | Slot | Focus | Resource | Output |
|-----|------|-------|----------|--------|
| Sat | 09:00–11:30 | NeetCode 150 · Arrays and hashing (1/2) (DS-3). Solve LC-217, LC-242, LC-1, LC-49, LC-347 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new. Day 1 is also your diagnostic: note which ones you could not finish | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sat | 12:00–13:30 | Python for coding interviews — collections, heapq, bisect, sorting with key; redo LC-1 using each (IC-7). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sat | 14:30–16:30 | The system design interview framework (SD-1). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sat | 17:00–18:00 | LLD LD-1 Object-oriented programming — classes, interfaces, composition over inheritance; write one small example in Python and one in C++ | Topic lectures | `notes/lld/` note |
| Sat | 18:30–19:30 | Mock interview with Claude — diagnostic coding round: one unseen medium, 45 min, cold, in Python (IC-5) | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Sun | 09:00–11:30 | NeetCode 150 · Arrays and hashing (2/2), Two pointers DS-5 (DS-3). Solve LC-271, LC-238, LC-36, LC-128, LC-125 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sun | 12:00–13:30 | Processes and threads (CS-1). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sun | 14:30–16:30 | Back-of-the-envelope estimation — memorise the latency numbers (SD-2). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sun | 17:00–18:00 | LLD LD-2 SOLID principles — one violation and its fix for each letter, in Python | Topic lectures | `notes/lld/` note |
| Sun | 18:30–19:30 | Story BH-5 and BH-2 — write your 2-minute 'tell me about yourself' and set up the STAR story bank | Story template | `trackers/behavioral.md` story row (STAR, with a number) |
| Mon | 09:00–11:30 | NeetCode 150 · Two pointers, Sliding window DS-6 (DS-5). Solve LC-167, LC-15, LC-11, LC-42, LC-121 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Mon | 12:00–13:30 | Memory management — virtual memory, paging, stack vs heap (CS-2). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Mon | 14:30–16:30 | Networking and APIs for design — REST vs gRPC, WebSockets (SD-3). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Mon | 17:00–18:00 | LLD LD-3 Creational patterns — factory, builder, singleton; when each is a smell | Topic lectures | `notes/lld/` note |
| Mon | 18:30–19:30 | Story BH-6 — the EDR simulator deep dive: 12,000+ clients, ~120K events/sec, what you built and what you measured | Story template | `trackers/behavioral.md` story row (STAR, with a number) |
| Tue | 09:00–11:30 | NeetCode 150 · Sliding window (DS-6). Solve LC-3, LC-424, LC-567, LC-76, LC-239 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Tue | 12:00–13:30 | Synchronization and deadlocks — code a bounded producer-consumer queue in Python and in C++ (CS-3). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Tue | 14:30–16:30 | Load balancing — L4 vs L7, health checks (SD-4). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Tue | 17:00–18:00 | LLD LD-4 Structural patterns — adapter, decorator, facade, proxy | Topic lectures | `notes/lld/` note |
| Tue | 18:30–19:30 | Apply prep IC-4 — rewrite resume bullets with numbers; update LinkedIn headline and About for the target roles | Topic lectures | updated resume (keep it out of this repo) |
| Wed | 09:00–11:30 | NeetCode 150 · Stack (1/2) (DS-8). Solve LC-20, LC-155, LC-150, LC-22, LC-739 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Wed | 12:00–13:30 | Python internals and concurrency — GIL, threading vs multiprocessing vs asyncio (CS-4). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Wed | 14:30–16:30 | Caching — cache aside, write through, eviction, invalidation (SD-5). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Wed | 17:00–18:00 | LLD LD-5 Behavioral patterns — strategy, observer, command, state | Topic lectures | `notes/lld/` note |
| Wed | 18:30–19:30 | Story BH-6 — the performance bottleneck you found with the gRPC (mTLS) load generators: symptom, how you found it, fix, number | Story template | `trackers/behavioral.md` story row (STAR, with a number) |
| Thu | 09:00–11:30 | NeetCode 150 · Stack (2/2), Binary search DS-7 (DS-8). Solve LC-853, LC-84, LC-704, LC-74, LC-875 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Thu | 12:00–13:30 | Modern C++ essentials — RAII, smart pointers, move semantics, vtable; skim DS-1 C++ STL (CS-5). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Thu | 14:30–16:30 | Databases — SQL vs NoSQL, indexes, replication, isolation (SD-6). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Thu | 17:00–18:00 | LLD LD-6 UML for interviews — draw class and sequence diagrams for a parking lot | Topic lectures | `notes/lld/` note |
| Thu | 18:30–19:30 | Mock interview with Codex — DSA round: two unseen mediums from this week's patterns, 45 min total (IC-5) | Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 09:00–11:30 | Mock loop — coding round with Claude (2 unseen mediums, 45 min, Python), then system design round with Codex (45 min) on this week's topics | Claude / Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 12:00–13:30 | Redo cold every problem you missed or were slow on this week, no notes; add repeat misses to `trackers/weak-areas.md` | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Fri | 14:30–16:00 | Mock interview with Claude — behavioural and hiring-manager round on this week's stories | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 16:30–17:30 | Weekly review — fill `reviews/weekly/`, update `trackers/progress.md` and `trackers/weak-areas.md`, move next week's weak spots into the redo list | — | `reviews/weekly/` note |

### Week 2 — NeetCode 150: binary search → trees · networking and SQL · distributed-systems building blocks
**Hours: 44** | **Topics: DS-13 … DS-17, DS-27, DS-18, CS-6 … CS-9, QA-6, SD-7 … SD-10, SD-12, SD-13, LD-7, LD-8, LD-11 … LD-13, LD-15, BH-3, BH-4, BH-6, IC-4**

| Day | Slot | Focus | Resource | Output |
|-----|------|-------|----------|--------|
| Sat | 09:00–11:30 | NeetCode 150 · Binary search, Linked list DS-10 (DS-7). Solve LC-153, LC-33, LC-981, LC-4, LC-206 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sat | 12:00–13:30 | TCP/IP and TLS — handshake, congestion control, mTLS (you used it — say where) (CS-6). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sat | 14:30–16:30 | Sharding and consistent hashing (SD-7). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sat | 17:00–18:00 | LLD LD-8 Parking lot — full class design in Python in 60 min, then review | Topic lectures | `notes/lld/` note |
| Sat | 18:30–19:30 | Story BH-6 — a production failure or regression you owned: what broke, how you triaged, what you changed | Story template | `trackers/behavioral.md` story row (STAR, with a number) |
| Sun | 09:00–11:30 | NeetCode 150 · Linked list (1/2) (DS-10). Solve LC-21, LC-143, LC-19, LC-138, LC-2 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sun | 12:00–13:30 | HTTP/2 and gRPC — multiplexing, protobuf, streaming, load-balancing long-lived connections (CS-7). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sun | 14:30–16:30 | CAP, consistency models, quorum, leader election (SD-8). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sun | 17:00–18:00 | LLD LD-13 Rate limiter LLD — token bucket, thread safe, in Python then C++ | Topic lectures | `notes/lld/` note |
| Sun | 18:30–19:30 | Story BH-3 — a disagreement with a peer or manager, and leading without authority | Story template | `trackers/behavioral.md` story row (STAR, with a number) |
| Mon | 09:00–11:30 | NeetCode 150 · Linked list (2/2) (DS-10). Solve LC-141, LC-287, LC-146, LC-23, LC-25 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Mon | 12:00–13:30 | Linux for engineers — file descriptors, epoll, cgroups and namespaces, strace and perf (CS-8). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Mon | 14:30–16:30 | Message queues and streaming — Kafka, delivery semantics, backpressure (SD-9). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Mon | 17:00–18:00 | LLD LD-15 Logging framework and pub-sub | Topic lectures | `notes/lld/` note |
| Mon | 18:30–19:30 | Apply IC-4 — build the target list: 30 companies in three tiers (practice, realistic, dream); ask 5 people for referrals | Topic lectures | `trackers/progress.md` applications table |
| Tue | 09:00–11:30 | NeetCode 150 · Trees (1/3) (DS-13). Solve LC-226, LC-104, LC-543, LC-110, LC-100 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Tue | 12:00–13:30 | SQL and database internals — joins, GROUP BY, window functions, isolation levels; 10 SQLBolt or pgexercises problems (CS-9). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Tue | 14:30–16:30 | Rate limiting — token bucket, sliding window, distributed limiter (SD-10). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Tue | 17:00–18:00 | LLD LD-11 Splitwise — expense sharing design | Topic lectures | `notes/lld/` note |
| Tue | 18:30–19:30 | Story BH-6 — mentoring and the Claude Code / Codex rollout to your team: what changed, measured how | Story template | `trackers/behavioral.md` story row (STAR, with a number) |
| Wed | 09:00–11:30 | NeetCode 150 · Trees (2/3), BST DS-15 (DS-13). Solve LC-572, LC-235, LC-102, LC-199, LC-1448 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Wed | 12:00–13:30 | Docker and Kubernetes — pods, deployments, services, probes, autoscaling; tie it to the 50,000-agent load setup (QA-6). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Wed | 14:30–16:30 | Unique ID generation — Snowflake (SD-12). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Wed | 17:00–18:00 | LLD LD-12 Movie ticket booking — seat locking and concurrency | Topic lectures | `notes/lld/` note |
| Wed | 18:30–19:30 | Mock interview with Claude — core CS rapid-fire: 15 questions from CS-1 … CS-8, 2 minutes each | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Thu | 09:00–11:30 | NeetCode 150 · Trees (3/3), BST DS-15 (DS-14). Solve LC-98, LC-230, LC-105, LC-124, LC-297 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Thu | 12:00–13:30 | SQL practice part 2 — 15 more problems: window functions, self-joins, second-highest per group (CS-9). One lecture, the reading, then write the note and answer the 10 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Thu | 14:30–16:30 | Design a URL shortener — your first full case study (SD-13). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Thu | 17:00–18:00 | LLD LD-7 Concurrency in C++ — threads, mutex, condition variable; thread-safe queue | Topic lectures | `notes/lld/` note |
| Thu | 18:30–19:30 | Story BH-4 — a failure, an ambiguous problem, hard feedback you received | Story template | `trackers/behavioral.md` story row (STAR, with a number) |
| Fri | 09:00–11:30 | Mock loop — coding round with Claude (2 unseen mediums, 45 min, Python), then system design round with Codex (45 min) on this week's topics | Claude / Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 12:00–13:30 | Redo cold every problem you missed or were slow on this week, no notes; add repeat misses to `trackers/weak-areas.md` | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Fri | 14:30–16:00 | Mock interview with Claude — behavioural and hiring-manager round on this week's stories | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 16:30–17:30 | Weekly review — fill `reviews/weekly/`, update `trackers/progress.md` and `trackers/weak-areas.md`, move next week's weak spots into the redo list | — | `reviews/weekly/` note |

