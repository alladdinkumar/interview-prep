"""Write plan/phase-*.md — the 6-week, full-time interview plan — from the tables below.

    python scripts/make_plan.py

The phase files are the source of truth the planner reads; this script exists so the
42 days stay consistent (same slots, same rhythm). Edit the tables here and re-run, or
edit the phase files by hand afterwards — both are fine. Standard library only.

Week = Saturday to Friday (Day 1 is Saturday 2026-11-28). Six study days, then a
mock-and-review Friday.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = ROOT / "plan"
DAYS = ["Sat", "Sun", "Mon", "Tue", "Wed", "Thu"]
DSA, CORE, SD, LAB, EVE = "09:00–11:30", "12:00–13:30", "14:30–16:30", "17:00–18:00", "18:30–19:30"
F1, F2, F3, F4 = "09:00–11:30", "12:00–13:30", "14:30–16:00", "16:30–17:30"

DSA_LOG = "`trackers/dsa.md` row per problem: minutes, first try Y/N, pattern"
CORE_OUT = "the topic note: 5-minute spoken answer + the 10 questions answered aloud"
SD_OUT = "`trackers/hld.md` row; design note with numbers and a diagram"
MOCK_OUT = "`trackers/mocks.md` row: round, score 1-4, the one thing to fix"
STORY_OUT = "`trackers/behavioral.md` story row (STAR, with a number)"
APPLY_OUT = "`trackers/progress.md` applications table"

# ---- per week: title, topics line, then six days of five sessions ----------------
# Each session: (focus, resource, output). Problems as LC-<n>, topics as XX-<n>.

def dsa(topic, name, probs, extra=""):
    ps = ", ".join(f"LC-{p}" for p in probs)
    return (f"{name} ({topic}). Solve {ps} in Python — 25 min cap each, say the approach and complexity "
            f"out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new{extra}",
            "LeetCode", DSA_LOG)


def core(topic, what):
    return (f"{what} ({topic}). One lecture, the reading, then write the note and answer the 10 questions out loud",
            "Topic lectures", CORE_OUT)


def sd(topic, what):
    return (f"{what} ({topic}). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, "
            f"data model, diagram, two deep dives, what breaks at 100x", "Topic lectures", SD_OUT)


WEEKS = [
  # ------------------------------------------------------------------ Week 1
  ("NeetCode 150: arrays → binary search · OS and concurrency · design fundamentals",
   "IC-7, DS-3, DS-5, DS-6, DS-8, DS-7, DS-10, CS-1 … CS-5, SD-1 … SD-6, LD-1 … LD-6, BH-2, BH-5, BH-6, IC-4",
   [
    [dsa("DS-3", "NeetCode 150 · Arrays and hashing (1/2)", [217, 242, 1, 49, 347], ". Day 1 is also your diagnostic: note which ones you could not finish"),
     core("IC-7", "Python for coding interviews — collections, heapq, bisect, sorting with key; redo LC-1 using each"),
     sd("SD-1", "The system design interview framework"),
     ("LLD LD-1 Object-oriented programming — classes, interfaces, composition over inheritance; write one small example in Python and one in C++", "Topic lectures", "`notes/lld/` note"),
     ("Mock interview with Claude — diagnostic coding round: one unseen medium, 45 min, cold, in Python (IC-5)", "Claude", MOCK_OUT)],
    [dsa("DS-3", "NeetCode 150 · Arrays and hashing (2/2), Two pointers DS-5", [271, 238, 36, 128, 125]),
     core("CS-1", "Processes and threads"),
     sd("SD-2", "Back-of-the-envelope estimation — memorise the latency numbers"),
     ("LLD LD-2 SOLID principles — one violation and its fix for each letter, in Python", "Topic lectures", "`notes/lld/` note"),
     ("Story BH-5 and BH-2 — write your 2-minute 'tell me about yourself' and set up the STAR story bank", "Story template", STORY_OUT)],
    [dsa("DS-5", "NeetCode 150 · Two pointers, Sliding window DS-6", [167, 15, 11, 42, 121]),
     core("CS-2", "Memory management — virtual memory, paging, stack vs heap"),
     sd("SD-3", "Networking and APIs for design — REST vs gRPC, WebSockets"),
     ("LLD LD-3 Creational patterns — factory, builder, singleton; when each is a smell", "Topic lectures", "`notes/lld/` note"),
     ("Story BH-6 — the EDR simulator deep dive: 12,000+ clients, ~120K events/sec, what you built and what you measured", "Story template", STORY_OUT)],
    [dsa("DS-6", "NeetCode 150 · Sliding window", [3, 424, 567, 76, 239]),
     core("CS-3", "Synchronization and deadlocks — code a bounded producer-consumer queue in Python and in C++"),
     sd("SD-4", "Load balancing — L4 vs L7, health checks"),
     ("LLD LD-4 Structural patterns — adapter, decorator, facade, proxy", "Topic lectures", "`notes/lld/` note"),
     ("Apply prep IC-4 — rewrite resume bullets with numbers; update LinkedIn headline and About for the target roles", "Topic lectures", "updated resume (keep it out of this repo)")],
    [dsa("DS-8", "NeetCode 150 · Stack (1/2)", [20, 155, 150, 22, 739]),
     core("CS-4", "Python internals and concurrency — GIL, threading vs multiprocessing vs asyncio"),
     sd("SD-5", "Caching — cache aside, write through, eviction, invalidation"),
     ("LLD LD-5 Behavioral patterns — strategy, observer, command, state", "Topic lectures", "`notes/lld/` note"),
     ("Story BH-6 — the performance bottleneck you found with the gRPC (mTLS) load generators: symptom, how you found it, fix, number", "Story template", STORY_OUT)],
    [dsa("DS-8", "NeetCode 150 · Stack (2/2), Binary search DS-7", [853, 84, 704, 74, 875]),
     core("CS-5", "Modern C++ essentials — RAII, smart pointers, move semantics, vtable; skim DS-1 C++ STL"),
     sd("SD-6", "Databases — SQL vs NoSQL, indexes, replication, isolation"),
     ("LLD LD-6 UML for interviews — draw class and sequence diagrams for a parking lot", "Topic lectures", "`notes/lld/` note"),
     ("Mock interview with Codex — DSA round: two unseen mediums from this week's patterns, 45 min total (IC-5)", "Codex", MOCK_OUT)],
   ]),
  # ------------------------------------------------------------------ Week 2
  ("NeetCode 150: binary search → trees · networking and SQL · distributed-systems building blocks",
   "DS-13 … DS-17, DS-27, DS-18, CS-6 … CS-9, QA-6, SD-7 … SD-10, SD-12, SD-13, LD-7, LD-8, LD-11 … LD-13, LD-15, BH-3, BH-4, BH-6, IC-4",
   [
    [dsa("DS-7", "NeetCode 150 · Binary search, Linked list DS-10", [153, 33, 981, 4, 206]),
     core("CS-6", "TCP/IP and TLS — handshake, congestion control, mTLS (you used it — say where)"),
     sd("SD-7", "Sharding and consistent hashing"),
     ("LLD LD-8 Parking lot — full class design in Python in 60 min, then review", "Topic lectures", "`notes/lld/` note"),
     ("Story BH-6 — a production failure or regression you owned: what broke, how you triaged, what you changed", "Story template", STORY_OUT)],
    [dsa("DS-10", "NeetCode 150 · Linked list (1/2)", [21, 143, 19, 138, 2]),
     core("CS-7", "HTTP/2 and gRPC — multiplexing, protobuf, streaming, load-balancing long-lived connections"),
     sd("SD-8", "CAP, consistency models, quorum, leader election"),
     ("LLD LD-13 Rate limiter LLD — token bucket, thread safe, in Python then C++", "Topic lectures", "`notes/lld/` note"),
     ("Story BH-3 — a disagreement with a peer or manager, and leading without authority", "Story template", STORY_OUT)],
    [dsa("DS-10", "NeetCode 150 · Linked list (2/2)", [141, 287, 146, 23, 25]),
     core("CS-8", "Linux for engineers — file descriptors, epoll, cgroups and namespaces, strace and perf"),
     sd("SD-9", "Message queues and streaming — Kafka, delivery semantics, backpressure"),
     ("LLD LD-15 Logging framework and pub-sub", "Topic lectures", "`notes/lld/` note"),
     ("Apply IC-4 — build the target list: 30 companies in three tiers (practice, realistic, dream); ask 5 people for referrals", "Topic lectures", APPLY_OUT)],
    [dsa("DS-13", "NeetCode 150 · Trees (1/3)", [226, 104, 543, 110, 100]),
     core("CS-9", "SQL and database internals — joins, GROUP BY, window functions, isolation levels; 10 SQLBolt or pgexercises problems"),
     sd("SD-10", "Rate limiting — token bucket, sliding window, distributed limiter"),
     ("LLD LD-11 Splitwise — expense sharing design", "Topic lectures", "`notes/lld/` note"),
     ("Story BH-6 — mentoring and the Claude Code / Codex rollout to your team: what changed, measured how", "Story template", STORY_OUT)],
    [dsa("DS-13", "NeetCode 150 · Trees (2/3), BST DS-15", [572, 235, 102, 199, 1448]),
     core("QA-6", "Docker and Kubernetes — pods, deployments, services, probes, autoscaling; tie it to the 50,000-agent load setup"),
     sd("SD-12", "Unique ID generation — Snowflake"),
     ("LLD LD-12 Movie ticket booking — seat locking and concurrency", "Topic lectures", "`notes/lld/` note"),
     ("Mock interview with Claude — core CS rapid-fire: 15 questions from CS-1 … CS-8, 2 minutes each", "Claude", MOCK_OUT)],
    [dsa("DS-14", "NeetCode 150 · Trees (3/3), BST DS-15", [98, 230, 105, 124, 297]),
     core("CS-9", "SQL practice part 2 — 15 more problems: window functions, self-joins, second-highest per group"),
     sd("SD-13", "Design a URL shortener — your first full case study"),
     ("LLD LD-7 Concurrency in C++ — threads, mutex, condition variable; thread-safe queue", "Topic lectures", "`notes/lld/` note"),
     ("Story BH-4 — a failure, an ambiguous problem, hard feedback you received", "Story template", STORY_OUT)],
   ]),
  # ------------------------------------------------------------------ Week 3
  ("NeetCode 150: tries, heap, backtracking, graphs · testing and performance · your-domain designs",
   "DS-19 … DS-23, DS-26, QA-1 … QA-5, SD-26, SD-23, SD-15, SD-22, SD-14, SD-27, LD-9, IC-4, IC-5, BH-6",
   [
    [dsa("DS-27", "NeetCode 150 · Tries, Heap DS-16", [208, 211, 212, 703, 1046]),
     core("QA-1", "Test strategy — test pyramid, risk-based testing, what to automate"),
     sd("SD-26", "Design a telemetry ingestion pipeline for 1M EDR endpoints — your home ground; go deep"),
     ("Testing lab QA-1 — write a full test plan for the URL shortener from last week: functional, API, load, failure", "Topic lectures", "`notes/qa/` note"),
     ("Apply IC-4 — 10 applications to the practice tier, 3 referral asks", "Topic lectures", APPLY_OUT)],
    [dsa("DS-16", "NeetCode 150 · Heap and priority queue", [973, 215, 621, 355, 295]),
     core("QA-2", "Test automation framework design — pytest fixtures and scopes, page objects, data-driven, parallel"),
     sd("SD-23", "Design a metrics monitoring and alerting system"),
     ("Testing lab QA-2 — build a pytest skeleton for a REST API: fixtures, parametrised tests, xdist parallel run, HTML report", "Topic lectures", "`notes/qa/` note"),
     ("Mock interview with Claude — SDET / test-design round: 'how would you test X' plus framework design (QA-1, QA-2)", "Claude", MOCK_OUT)],
    [dsa("DS-17", "NeetCode 150 · Backtracking (1/2)", [78, 39, 46, 90, 40]),
     core("QA-3", "CI/CD and flaky tests — causes, quarantine, retries, test impact analysis"),
     sd("SD-15", "Design a chat system"),
     ("Testing lab QA-3 — write a CI pipeline (Jenkinsfile or GitHub Actions) with stages, quality gates and flaky-test quarantine", "Topic lectures", "`notes/qa/` note"),
     ("Apply IC-4 — 10 applications, follow up on referrals", "Topic lectures", APPLY_OUT)],
    [dsa("DS-18", "NeetCode 150 · Backtracking (2/2), Graphs DS-19", [79, 131, 17, 51, 200]),
     core("QA-4", "API and contract testing — schema validation, Pact, mocks vs stubs, testing gRPC"),
     sd("SD-22", "Design a notification system"),
     ("Testing lab QA-4 — consumer-driven contract test between two tiny Python services", "Topic lectures", "`notes/qa/` note"),
     ("Mock interview with Codex — coding round in C++: two mediums from weeks 1–3", "Codex", MOCK_OUT)],
    [dsa("DS-19", "NeetCode 150 · Graphs (1/3), BFS DS-20", [133, 695, 417, 130, 994]),
     core("QA-5", "Performance and load testing — p99, open vs closed model, coordinated omission, Little's law"),
     sd("SD-14", "Design a distributed key-value store"),
     ("Testing lab QA-5 — Locust (or k6) against a local service: ramp, find the knee, report p50/p95/p99 and throughput", "Topic lectures", "`notes/qa/` note"),
     ("Apply IC-4 — 10 applications to the realistic tier", "Topic lectures", APPLY_OUT)],
    [dsa("DS-21", "NeetCode 150 · Graphs (2/3) — topological sort, union find DS-22", [286, 207, 210, 684, 323]),
     core("QA-5", "Performance part 2 — redo your 120K events/sec story with Little's law, the bottleneck, and the USE method"),
     sd("SD-27", "Design a distributed job scheduler"),
     ("LLD LD-9 Elevator system — state pattern, scheduling", "Topic lectures", "`notes/lld/` note"),
     ("Mock interview with Claude — behavioural round, tech-lead focus (BH-6)", "Claude", MOCK_OUT)],
   ]),
  # ------------------------------------------------------------------ Week 4
  ("NeetCode 150: advanced graphs and DP · AI engineering · classic product designs",
   "DS-25, DS-28 … DS-32, AI-1 … AI-6, SD-16, SD-19, SD-20, SD-24, SD-21, SD-18, LD-10, LD-14, IC-4, IC-5",
   [
    [dsa("DS-22", "NeetCode 150 · Graphs (3/3), Advanced graphs DS-23, MST DS-24", [261, 127, 332, 1584, 743]),
     core("AI-1", "LLM fundamentals — tokens, embeddings, attention, context window, temperature"),
     sd("SD-16", "Design a news feed"),
     ("AI lab AI-6 — AI-assisted coding round practice with Codex: build a small CLI with tests in 45 min; review and correct every diff out loud", "Codex", "`notes/ai/` note: what the tool got wrong"),
     ("Apply IC-4 — 10 applications to the realistic tier", "Topic lectures", APPLY_OUT)],
    [dsa("DS-23", "NeetCode 150 · Advanced graphs, 1-D DP DS-28", [778, 269, 787, 70, 746]),
     core("AI-2", "Retrieval augmented generation — chunking, vector search, hybrid search, reranking"),
     sd("SD-19", "Design a web crawler"),
     ("AI lab AI-2 — build a tiny RAG over your own notes folder in Python (embeddings + top-k + answer)", "Topic lectures", "`notes/ai/` note"),
     ("Mock interview with Claude — DP and greedy coding round, 2 mediums, Python", "Claude", MOCK_OUT)],
    [dsa("DS-28", "NeetCode 150 · 1-D DP (1/2)", [198, 213, 5, 647, 91]),
     core("AI-3", "AI agents and tool use — function calling, agent loop, MCP, guardrails"),
     sd("SD-20", "Design file storage and sync (Dropbox / Drive)"),
     ("AI lab AI-3 — a tool-calling agent with two tools; log every step", "Topic lectures", "`notes/ai/` note"),
     ("Apply IC-4 — 10 applications, start the dream tier", "Topic lectures", APPLY_OUT)],
    [dsa("DS-28", "NeetCode 150 · 1-D DP (2/2), knapsack DS-30, LIS DS-32", [322, 152, 139, 300, 416]),
     core("AI-4", "Evaluating and testing LLM applications — evals, LLM-as-a-judge, golden sets"),
     sd("SD-24", "Design a payment system — idempotency, ledger"),
     ("AI lab AI-4 — write 10 evals for yesterday's RAG; run them, record pass rate", "Topic lectures", "`notes/ai/` note"),
     ("Mock interview with a human on Pramp or interviewing.io — coding round", "Mock platform", MOCK_OUT)],
    [dsa("DS-29", "NeetCode 150 · 2-D DP (1/2), DP on strings DS-31", [62, 1143, 309, 518, 494]),
     core("AI-5", "Serving LLMs at scale — TTFT, batching, KV cache, quantisation, semantic cache"),
     sd("SD-21", "Design a proximity service"),
     ("LLD LD-14 Vending machine and ATM — state pattern", "Topic lectures", "`notes/lld/` note"),
     ("Apply IC-4 — 10 applications; reply to every recruiter within a day", "Topic lectures", APPLY_OUT)],
    [dsa("DS-31", "NeetCode 150 · 2-D DP (2/2)", [97, 329, 115, 72, 312]),
     core("AI-6", "AI-assisted software engineering — reviewing AI code, spec-driven work, your rollout story"),
     sd("SD-18", "Design search autocomplete"),
     ("LLD LD-10 Game design — snake and ladder or tic-tac-toe, extensible", "Topic lectures", "`notes/lld/` note"),
     ("Mock interview with Claude — system design: telemetry ingestion SD-26, full 45 min", "Claude", MOCK_OUT)],
   ]),
  # ------------------------------------------------------------------ Week 5
  ("NeetCode 150 finish: greedy, intervals, math, bits · revision · machine coding",
   "DS-4, DS-40, DS-9, DS-41, DS-35, DS-36, DS-11, DS-12, DS-34, SD-17, SD-25, SD-26, AI-2, AI-5, QA-5, CS-1 … CS-9, QA-1, QA-3, LD-7, IC-5",
   [
    [dsa("DS-25", "NeetCode 150 · 2-D DP finish, Greedy", [10, 53, 55, 45, 134]),
     ("Rapid revision CS-1, CS-2, CS-3 — answer all 30 questions out loud without notes; rewrite the weak ones", "Topic lectures", CORE_OUT),
     sd("SD-17", "Design video streaming (YouTube)"),
     ("Machine coding DS-41 LD-7 — LRU cache in C++ with the project in `projects/lld/01-lru-cache`, then in Python, 60 min", "Topic lectures", "project tests passing"),
     ("Apply IC-4 — 10 applications; schedule interviews from week 6 onward", "Topic lectures", APPLY_OUT)],
    [dsa("DS-25", "NeetCode 150 · Greedy, Intervals DS-26", [846, 1899, 763, 678, 57]),
     ("Rapid revision CS-4, CS-5 — Python and C++ internals, 20 questions out loud", "Topic lectures", CORE_OUT),
     sd("AI-2", "Design a RAG assistant over 10 million internal documents, with permissions (with AI-5)"),
     ("Machine coding LD-15 — notification service (pub-sub), `projects/lld/02-notification-service`, 60 min", "Topic lectures", "project tests passing"),
     ("Mock interview with Codex — AI-assisted coding round: extend the LRU cache with TTL using the tool; narrate every review decision (AI-6)", "Codex", MOCK_OUT)],
    [dsa("DS-26", "NeetCode 150 · Intervals", [56, 435, 252, 253, 1851]),
     ("Rapid revision CS-6, CS-7, CS-8 — networking and Linux, 30 questions out loud", "Topic lectures", CORE_OUT),
     sd("SD-25", "Design collaborative editing (Google Docs)"),
     ("Machine coding LD-8 — parking lot in Python, timed 60 min, with tests", "Topic lectures", "`notes/lld/` note"),
     ("Mock interview with a human on Pramp or interviewing.io — system design round", "Mock platform", MOCK_OUT)],
    [dsa("DS-36", "NeetCode 150 · Math and geometry", [48, 54, 73, 202, 66]),
     ("Rapid revision QA-1, QA-3, QA-5 — testing and performance, 30 questions out loud", "Topic lectures", CORE_OUT),
     sd("SD-26", "Telemetry ingestion at 100x — redo SD-26 from scratch in 45 min, then go to 100 million endpoints"),
     ("Machine coding LD-11 — Splitwise, `projects/lld/05-splitwise`, 60 min", "Topic lectures", "project tests passing"),
     ("Mock interview with Claude — hiring-manager round: project deep dive and leadership (BH-6)", "Claude", MOCK_OUT)],
    [dsa("DS-36", "NeetCode 150 · Math, Bit manipulation DS-35", [50, 43, 2013, 136, 191]),
     ("Rapid revision AI-2, AI-4, AI-5 — RAG, evals, serving, 30 questions out loud", "Topic lectures", CORE_OUT),
     sd("QA-5", "Design a distributed load-testing platform that drives 1 million virtual users (with SD-9)"),
     ("Machine coding LD-12 — ticket booking, `projects/lld/06-ticket-booking`, 60 min", "Topic lectures", "project tests passing"),
     ("Apply IC-4 — 10 applications; prepare questions to ask each interviewer", "Topic lectures", APPLY_OUT)],
    [dsa("DS-35", "NeetCode 150 · Bit manipulation — NeetCode 150 complete", [338, 190, 268, 371, 7]),
     ("Rapid revision CS-9, QA-6 — SQL (10 problems timed) and Kubernetes", "Topic lectures", CORE_OUT),
     sd("SD-10", "Design an LLM API gateway with per-tenant rate limits and a semantic cache (with AI-5)"),
     ("Mock interview with Claude — LLD round: design an elevator or a cache with eviction policies, 45 min", "Claude", MOCK_OUT),
     ("Mock interview with Codex — SDET round: test plan + automation strategy for a payment system (QA-1, QA-4)", "Codex", MOCK_OUT)],
   ]),
  # ------------------------------------------------------------------ Week 6
  ("Interview mode · unseen problems beyond NeetCode 150 · full loops every day",
   "DS-7, DS-8, DS-10, DS-13, DS-14, DS-16, DS-19, DS-20, DS-17, DS-25, DS-6, DS-28, DS-31, DS-26, DS-3, DS-12, SD-13, SD-15, SD-26, SD-10, SD-16, SD-27, IC-5, IC-6, BH-6",
   [
    [dsa("DS-7", "Beyond NeetCode 150 — timed mixed set — binary search and stacks (DS-8)", [34, 162, 1011, 735, 402], "; 20 min cap now, interview pace"),
     ("Rapid fire — 20 questions drawn from CS-1 … CS-9, 2 minutes each, recorded on your phone; replay and fix", "Topic lectures", CORE_OUT),
     sd("SD-13", "Timed full design, 45 min, no notes: URL shortener"),
     ("Mock interview with Claude — LLD round, 45 min", "Claude", MOCK_OUT),
     ("Apply IC-4 — follow up on every open process; 5 new applications", "Topic lectures", APPLY_OUT)],
    [dsa("DS-10", "Beyond NeetCode 150 — timed mixed set — linked lists and trees (DS-13, DS-14)", [142, 148, 116, 113], "; 20 min cap"),
     ("Rapid fire — 20 questions from QA-1 … QA-6", "Topic lectures", CORE_OUT),
     sd("SD-15", "Timed full design, 45 min: chat system"),
     ("Mock interview with Codex — AI-assisted coding round, 60 min (AI-6)", "Codex", MOCK_OUT),
     ("Story BH-6 — final pass over all stories: each under 2 minutes, each with a number", "Story template", STORY_OUT)],
    [dsa("DS-16", "Beyond NeetCode 150 — timed mixed set — heaps and graphs (DS-19)", [767, 692, 1642, 785], "; 20 min cap"),
     ("Rapid fire — 20 questions from AI-1 … AI-6", "Topic lectures", CORE_OUT),
     sd("SD-26", "Timed full design, 45 min: telemetry ingestion, presented as if to a hiring panel"),
     ("Mock interview with a human on Pramp or interviewing.io — coding round", "Mock platform", MOCK_OUT),
     ("Apply IC-4 — 5 applications; prepare 'why this company' for every scheduled interview", "Topic lectures", APPLY_OUT)],
    [dsa("DS-20", "Beyond NeetCode 150 — timed mixed set — BFS, backtracking, greedy (DS-17, DS-25)", [752, 216, 1029, 1004], "; 20 min cap"),
     ("Rapid fire — CS-9 SQL: 8 problems timed", "Topic lectures", CORE_OUT),
     sd("SD-10", "Timed full design, 45 min: distributed rate limiter"),
     ("Mock interview with Claude — SDET round, 45 min (QA-2, QA-5)", "Claude", MOCK_OUT),
     ("Story IC-6 — offer and negotiation: know your number, your notice period answer, competing offers", "Topic lectures", "`notes/interview/` note")],
    [dsa("DS-28", "Beyond NeetCode 150 — timed mixed set — DP (DS-31, DS-26)", [279, 740, 583, 1288], "; 20 min cap"),
     ("Rapid fire — weakest 20 questions from `trackers/weak-areas.md`", "Topic lectures", CORE_OUT),
     sd("SD-16", "Timed full design, 45 min: news feed"),
     ("Mock interview with Codex — system design round, 45 min", "Codex", MOCK_OUT),
     ("Apply IC-4 — 5 applications; follow-ups", "Topic lectures", APPLY_OUT)],
    [dsa("DS-3", "Beyond NeetCode 150 — final timed mixed set (DS-6, DS-12)", [454, 904, 901, 1834], "; 20 min cap"),
     ("Rapid fire — 20 random questions from all areas", "Topic lectures", CORE_OUT),
     sd("SD-27", "Timed full design, 45 min: job scheduler"),
     ("Mock interview with Claude — full behavioural round (BH-6)", "Claude", MOCK_OUT),
     ("Weekly review prep — list every company in process, next step, date", "Topic lectures", APPLY_OUT)],
   ]),
]


def friday(week):
    late = week >= 4
    return [
        (F1, f"Mock loop — coding round with Claude (2 unseen mediums, 45 min, Python), then system design round with Codex (45 min) on this week's topics", "Claude / Codex", MOCK_OUT),
        (F2, "Redo cold every problem you missed or were slow on this week, no notes; add repeat misses to `trackers/weak-areas.md`", "LeetCode", DSA_LOG),
        (F3, ("Mock interview with a human — Pramp or interviewing.io; behavioural or coding" if late else
              "Mock interview with Claude — behavioural and hiring-manager round on this week's stories"),
         "Mock platform" if late else "Claude", MOCK_OUT),
        (F4, "Weekly review — fill `reviews/weekly/`, update `trackers/progress.md` and `trackers/weak-areas.md`, move next week's weak spots into the redo list", "—", "`reviews/weekly/` note"),
    ]


PHASES = [
    (1, "Foundations", 1, 2,
     "Every core pattern up to graphs, the OS/networking/Python/C++ fundamentals, the design building blocks, "
     "and your stories. By the end of week 2 you should explain any core-CS topic in five minutes and design "
     "a URL shortener without notes."),
    (2, "Depth", 3, 4,
     "Graphs and DP, the testing and performance track (your differentiator), the AI-engineering track, "
     "and the case studies interviewers actually ask. Applications start in week 3, so the first real "
     "interviews land in week 5 and 6 while you are sharpest."),
    (3, "Interview mode", 5, 6,
     "Hard patterns, revision, machine coding, AI- and testing-flavoured designs, then a week of timed "
     "sets and full loops every day."),
]

HEADER = """
---

## How to read the tables

- `LC-<n>` is a problem from `problems.md` (all verified); the planner links it, a free alternative when it is Premium, and solution videos for *after* an attempt.
- `DS-`, `AL-`, `CS-`, `QA-`, `AI-`, `SD-`, `LD-`, `BH-`, `IC-` ids are topics from the curriculum files; the planner shows three verified lectures, practice, reading, ten interview questions and your note file for each.
- Code in **Python** by default; the C++ sessions and the LLD projects keep C++ sharp.
- **Mock interview with Claude / Codex**: open a fresh chat, ask it to act as the interviewer for that round, do it timed and out loud, and log the score in `trackers/mocks.md`.
- Friday is the mock-and-review day.

---

## Weekly breakdown
"""


def main():
    for f in PLAN.glob("phase-*.md"):
        f.unlink()
    for num, title, w0, w1, why in PHASES:
        out = [f"# Phase {num} — {title} (Weeks {w0}–{w1})", "",
               f"**Weeks:** {w0}–{w1} · **Budget:** ~44 h a week, full time (six study days of ~7.5 h, Friday mocks ~5 h)",
               "**Dates:** worked out by the planner from the start date and any skipped days — see `PLAN.md`.",
               "", "---", "", "## Why this phase", "", why, HEADER]
        for w in range(w0, w1 + 1):
            title_w, topics, days = WEEKS[w - 1]
            out += [f"### Week {w} — {title_w}",
                    f"**Hours: 44** | **Topics: {topics}**", "",
                    "| Day | Slot | Focus | Resource | Output |",
                    "|-----|------|-------|----------|--------|"]
            for dname, sessions in zip(DAYS, days):
                for slot, (focus, res, outp) in zip((DSA, CORE, SD, LAB, EVE), sessions):
                    out.append(f"| {dname} | {slot} | {focus} | {res} | {outp} |")
            for slot, focus, res, outp in friday(w):
                out.append(f"| Fri | {slot} | {focus} | {res} | {outp} |")
            out.append("")
        slug = {1: "foundations", 2: "depth", 3: "interview-mode"}[num]
        (PLAN / f"phase-{num}-{slug}.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote", sorted(p.name for p in PLAN.glob("phase-*.md")))


if __name__ == "__main__":
    main()
