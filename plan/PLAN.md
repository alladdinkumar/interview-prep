# The 6-Week Interview Plan — Tech Lead switch (senior SWE / lead SDET)

**Who this is for:** a Tech Lead with 5+ years in test automation, performance engineering and
large-scale EDR simulation (Python, Go, C/C++, gRPC, Docker, Kubernetes, AWS), switching to a
senior backend / SWE role or a lead SDET / performance role at a product company.

**Shape:** full time, 6 weeks, **Saturday 28 Nov 2026 → Friday 8 Jan 2027**. Six study days of
about 7.5 hours, then a Friday of mocks and review. 42 days, 204 sessions, **all of NeetCode 150** (Python, with the
hardest of each day rewritten in C++) plus 25 unseen problems in week 6, 30 system designs, 20 LLD / machine-coding sessions, 32 scheduled mocks.

**Planner:** double-click `Start Planner.bat` locally, or the GitHub Pages copy. Open **Today**, do the
sessions top to bottom, tick each. Behind? **Skip this day** moves the rest of the plan by a day.

---

## What changed in 2026 interviews, and what it means here

| Change | What the plan does about it |
|---|---|
| Coding rounds did not go away; most live coding is still **without AI**. | A DSA block every study morning, Python by default, timed caps, solution videos only after an attempt. |
| **AI-assisted coding rounds** were added alongside them: you are graded on how you direct the tool and review its output. | AI-6 topic, AI labs in week 4, and AI-assisted mock rounds with Codex in weeks 4–6. |
| **System design starts at mid-level** and is usually the deciding round for a Tech Lead. | A design block every study afternoon from Day 1, not in a late phase; 30 designs, the last week timed. |
| Behavioural rounds now dig into **technical detail** of failures and decisions. | BH-6 Tech Lead stories built from your own numbers (12K clients, 120K events/sec, 50K agents). |
| LLM features are everywhere; design rounds ask "add AI to this". | AI-1 … AI-5 at the depth a design round needs: RAG, agents, evals, serving. Not ML theory. |
| Many Indian product companies run an **LLD / machine-coding** round. | LD- topics in weeks 1–2, machine-coding sessions in week 5, using the C++ projects in `projects/lld/`. |

## What to study, and how deep is enough

| Track | Topics | Enough when |
|---|---|---|
| **Coding (DSA)** | **NeetCode 150, in roadmap order** (you started it on Day 1): arrays/hashing → two pointers → sliding window → stack → binary search → linked list → trees → tries → heap → backtracking → graphs → advanced graphs → 1-D DP → 2-D DP → greedy → intervals → math → bits. Week 6: unseen problems beyond the list. | You solve an unseen medium in ≤25 min in Python, saying the approach and complexity before typing. Hards: you can explain the idea, not necessarily finish. |
| **Core CS** (CS-) | Processes/threads, memory, synchronization, Python internals (GIL, asyncio), modern C++, TCP/TLS/mTLS, HTTP/2 and gRPC, Linux (epoll, cgroups), SQL and isolation | You can explain each in 5 minutes with a diagram, and answer its 10 questions out loud. |
| **System design** (SD-) | Framework and estimation, LB, caching, databases, sharding, CAP, queues, rate limiting, IDs; then 18 case studies incl. telemetry ingestion and a job scheduler | You can run a 45-minute design alone: requirements with numbers, API, data model, diagram, two deep dives, and what breaks at 100x. |
| **LLD / machine coding** (LD-) | OOP, SOLID, the core patterns, UML; parking lot, rate limiter, logger, Splitwise, booking, elevator, vending machine | Working, extensible code in 60 minutes, and a clean answer to "now add requirement N+1". |
| **Testing and performance** (QA-) | Test strategy, framework design, CI and flaky tests, API/contract testing, load testing (p99, open vs closed model, coordinated omission), Kubernetes | You can answer "how would you test X" and "p99 doubled — what do you do" with structure and your own numbers. This is your differentiator in both SWE and SDET loops. |
| **AI engineering** (AI-) | LLM basics, RAG, agents and MCP, evals, serving at scale, AI-assisted coding | You can add an LLM feature to a design, say how you would test it, and run an AI-assisted coding round calmly. |
| **Stories** (BH-, IC-) | Tell me about yourself; 8 STAR stories; resume, referrals, negotiation | Each story under 2 minutes, in "I", with a number and a lesson. |

**Language:** Python for coding rounds, and C++ in parallel: every DSA block ends with the two
hardest problems rewritten in C++, plus C++ mocks, the C++ LLD projects and CS-5. Go and Python stay your stories' languages.

## The daily structure

| Time | Block | What |
|---|---|---|
| 09:00–11:30 | **DSA** | Five NeetCode 150 problems in order, Python, 25-minute cap each; then rewrite the two hardest in C++. Lecture only when a pattern is new. Log every problem. |
| 12:00–13:30 | **Core** | One CS / testing / AI topic: lecture, reading, note, 10 questions out loud. |
| 14:30–16:30 | **System design** | One lecture, then your own 45-minute design on paper, then compare. |
| 17:00–18:00 | **Lab** | LLD, testing labs (pytest, CI, Pact, Locust), AI labs (RAG, agent, evals), machine coding. |
| 18:30–19:30 | **Stories / applications / mock** | STAR stories, resume, applications from week 3, and mock rounds with Claude or Codex. |
| **Friday** | **Mock day** | Coding mock with Claude + design mock with Codex; cold redo of the week's misses; behavioural mock (human mocks from week 4); weekly review. |

## Week by week

| Week | Dates | Coding | Core | Design | Lab | Milestone |
|---|---|---|---|---|---|---|
| 1 | 28 Nov – 4 Dec | NC150 #1–30: arrays → binary search | Python for interviews, CS-1 … CS-5 | SD-1 … SD-6 fundamentals | LD-1 … LD-6 OOP and patterns | Diagnostic on Day 1; resume rewritten; 3 stories |
| 2 | 5 – 11 Dec | NC150 #31–60: binary search → linked list → trees | CS-6 … CS-9, Kubernetes | Sharding, CAP, Kafka, rate limiting, IDs, URL shortener | Parking lot, rate limiter, logger, Splitwise, booking, C++ concurrency | Target list of 30 companies; referrals asked |
| 3 | 12 – 18 Dec | NC150 #61–90: tries, heap, backtracking, graphs | QA-1 … QA-5 | **Telemetry ingestion**, metrics, chat, notifications, KV store, job scheduler | Testing labs: test plan, pytest, CI, Pact, Locust | **Start applying** (practice tier) |
| 4 | 19 – 25 Dec | NC150 #91–120: advanced graphs, 1-D and 2-D DP | AI-1 … AI-6 | News feed, crawler, Drive, payments, proximity, autocomplete | AI labs: AI-assisted round, RAG, agent, evals | First human mock; applying to realistic tier |
| 5 | 26 Dec – 1 Jan | NC150 #121–150: greedy, intervals, math, bits — list complete | Rapid revision of all core | YouTube, RAG system, Docs, telemetry at 100x, load-test platform, LLM gateway | Machine coding with the LLD projects | First real interviews scheduled |
| 6 | 2 – 8 Jan | Unseen problems beyond NC150, 20-min caps | Rapid fire, recorded | Six timed 45-min designs | A mock every day | Interview-ready; full loops |

## Mock interviews with Claude and Codex

They're in the plan as sessions (the focus says **Mock interview with Claude** or **with Codex**,
and what kind of round). For each one:

1. Open a fresh chat (claude.ai or Claude Code for Claude; ChatGPT / Codex for Codex).
2. Tell it the round type, your level (Tech Lead, senior SWE / lead SDET), the time limit, and
   that it must behave like a real interviewer: ask the question, wait, no hints unless you ask,
   probe with follow-ups, and score you at the end (1–4, with the one thing to fix).
3. Do it **timed and out loud** (type what you'd say). For coding, write the code in a plain
   editor with no autocomplete.
4. For the **AI-assisted coding round**, use Codex as the pair-programmer on a real small task
   and narrate every accept / reject; then ask Claude to grade the transcript and the diff.
5. Log every mock in `trackers/mocks.md`; anything scored below 3 goes into `trackers/weak-areas.md`.

From week 4, Fridays (and a few weekday evenings) use **human mocks** on Pramp or
interviewing.io. A human interviewer catches things a model does not.

## When to apply

- **Week 1:** resume and LinkedIn rewritten with numbers.
- **Week 2:** list of 30 target companies in three tiers (practice, realistic, dream); ask for 5 referrals.
- **Week 3:** apply to the practice tier, so the first screens land in week 4–5 as live practice.
- **Week 4–5:** realistic and dream tiers. Ask recruiters to schedule onsites in week 6 or after.
- **Week 6:** interview-ready; keep doing one timed set and one design a day while interviews run.

## Rules

1. Timer on for every problem; solution video only after an honest attempt.
2. Log every problem in `trackers/dsa.md`; misses go to `trackers/weak-areas.md` and come back on Friday.
3. Every design gets numbers. Every story gets a number.
4. Skip a day honestly rather than doubling up. The plan moves.
5. When the planner works, stop polishing it. The prep is the work.

## Files

| Path | What |
|---|---|
| `plan/phase-1-foundations.md`, `phase-2-depth.md`, `phase-3-interview-mode.md` | Every day, every session |
| `plan/curriculum-*.md` | All topics (155; 107 scheduled, the rest for reference) |
| `plan/problems.md`, `plan/problem-videos.md` | Verified LeetCode problems and solution videos |
| `plan/topic-videos.md`, `plan/topic-reading.md`, `plan/topic-questions.md` | Verified lectures, reading, 10 questions per topic |
| `scripts/make_plan.py` | Regenerates the phase files from one table |
| `notes/`, `trackers/`, `reviews/`, `daily-logs/` | What you write |
