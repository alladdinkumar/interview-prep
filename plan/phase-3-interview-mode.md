# Phase 3 — Interview mode (Weeks 5–6)

**Weeks:** 5–6 · **Budget:** ~44 h a week, full time (six study days of ~7.5 h, Friday mocks ~5 h)
**Dates:** worked out by the planner from the start date and any skipped days — see `PLAN.md`.

---

## Why this phase

Hard patterns, revision, machine coding, AI- and testing-flavoured designs, then a week of timed sets and full loops every day.

---

## How to read the tables

- `LC-<n>` is a problem from `problems.md` (all verified); the planner links it, a free alternative when it is Premium, and solution videos for *after* an attempt.
- `DS-`, `AL-`, `CS-`, `QA-`, `AI-`, `SD-`, `LD-`, `BH-`, `IC-` ids are topics from the curriculum files; the planner shows three verified lectures, practice, reading, ten interview questions and your note file for each.
- Code in **Python** by default; the C++ sessions and the LLD projects keep C++ sharp.
- **Mock interview with Claude / Codex**: open a fresh chat, ask it to act as the interviewer for that round, do it timed and out loud, and log the score in `trackers/mocks.md`.
- Friday is the mock-and-review day.

---

## Weekly breakdown

### Week 5 — NeetCode 150 finish: greedy, intervals, math, bits · revision · machine coding
**Hours: 44** | **Topics: DS-4, DS-40, DS-9, DS-41, DS-35, DS-36, DS-11, DS-12, DS-34, SD-17, SD-25, SD-26, AI-2, AI-5, QA-5, CS-1 … CS-9, QA-1, QA-3, LD-7, IC-5**

| Day | Slot | Focus | Resource | Output |
|-----|------|-------|----------|--------|
| Sat | 09:00–11:30 | NeetCode 150 · 2-D DP finish, Greedy (DS-25). Solve LC-10, LC-53, LC-55, LC-45, LC-134 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sat | 12:00–13:30 | Rapid revision CS-1, CS-2, CS-3 — answer all 30 questions out loud without notes; rewrite the weak ones | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sat | 14:30–16:30 | Design video streaming (YouTube) (SD-17). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sat | 17:00–18:00 | Machine coding DS-41 LD-7 — LRU cache in C++ with the project in `projects/lld/01-lru-cache`, then in Python, 60 min | Topic lectures | project tests passing |
| Sat | 18:30–19:30 | Apply IC-4 — 10 applications; schedule interviews from week 6 onward | Topic lectures | `trackers/progress.md` applications table |
| Sun | 09:00–11:30 | NeetCode 150 · Greedy, Intervals DS-26 (DS-25). Solve LC-846, LC-1899, LC-763, LC-678, LC-57 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sun | 12:00–13:30 | Rapid revision CS-4, CS-5 — Python and C++ internals, 20 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sun | 14:30–16:30 | Design a RAG assistant over 10 million internal documents, with permissions (with AI-5) (AI-2). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sun | 17:00–18:00 | Machine coding LD-15 — notification service (pub-sub), `projects/lld/02-notification-service`, 60 min | Topic lectures | project tests passing |
| Sun | 18:30–19:30 | Mock interview with Codex — AI-assisted coding round: extend the LRU cache with TTL using the tool; narrate every review decision (AI-6) | Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Mon | 09:00–11:30 | NeetCode 150 · Intervals (DS-26). Solve LC-56, LC-435, LC-252, LC-253, LC-1851 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Mon | 12:00–13:30 | Rapid revision CS-6, CS-7, CS-8 — networking and Linux, 30 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Mon | 14:30–16:30 | Design collaborative editing (Google Docs) (SD-25). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Mon | 17:00–18:00 | Machine coding LD-8 — parking lot in Python, timed 60 min, with tests | Topic lectures | `notes/lld/` note |
| Mon | 18:30–19:30 | Mock interview with a human on Pramp or interviewing.io — system design round | Mock platform | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Tue | 09:00–11:30 | NeetCode 150 · Math and geometry (DS-36). Solve LC-48, LC-54, LC-73, LC-202, LC-66 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Tue | 12:00–13:30 | Rapid revision QA-1, QA-3, QA-5 — testing and performance, 30 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Tue | 14:30–16:30 | Telemetry ingestion at 100x — redo SD-26 from scratch in 45 min, then go to 100 million endpoints (SD-26). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Tue | 17:00–18:00 | Machine coding LD-11 — Splitwise, `projects/lld/05-splitwise`, 60 min | Topic lectures | project tests passing |
| Tue | 18:30–19:30 | Mock interview with Claude — hiring-manager round: project deep dive and leadership (BH-6) | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Wed | 09:00–11:30 | NeetCode 150 · Math, Bit manipulation DS-35 (DS-36). Solve LC-50, LC-43, LC-2013, LC-136, LC-191 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Wed | 12:00–13:30 | Rapid revision AI-2, AI-4, AI-5 — RAG, evals, serving, 30 questions out loud | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Wed | 14:30–16:30 | Design a distributed load-testing platform that drives 1 million virtual users (with SD-9) (QA-5). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Wed | 17:00–18:00 | Machine coding LD-12 — ticket booking, `projects/lld/06-ticket-booking`, 60 min | Topic lectures | project tests passing |
| Wed | 18:30–19:30 | Apply IC-4 — 10 applications; prepare questions to ask each interviewer | Topic lectures | `trackers/progress.md` applications table |
| Thu | 09:00–11:30 | NeetCode 150 · Bit manipulation — NeetCode 150 complete (DS-35). Solve LC-338, LC-190, LC-268, LC-371, LC-7 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Thu | 12:00–13:30 | Rapid revision CS-9, QA-6 — SQL (10 problems timed) and Kubernetes | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Thu | 14:30–16:30 | Design an LLM API gateway with per-tenant rate limits and a semantic cache (with AI-5) (SD-10). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Thu | 17:00–18:00 | Mock interview with Claude — LLD round: design an elevator or a cache with eviction policies, 45 min | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Thu | 18:30–19:30 | Mock interview with Codex — SDET round: test plan + automation strategy for a payment system (QA-1, QA-4) | Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 09:00–11:30 | Mock loop — coding round with Claude (2 unseen mediums, 45 min, Python), then system design round with Codex (45 min) on this week's topics | Claude / Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 12:00–13:30 | Redo cold every problem you missed or were slow on this week, no notes; add repeat misses to `trackers/weak-areas.md` | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Fri | 14:30–16:00 | Mock interview with a human — Pramp or interviewing.io; behavioural or coding | Mock platform | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 16:30–17:30 | Weekly review — fill `reviews/weekly/`, update `trackers/progress.md` and `trackers/weak-areas.md`, move next week's weak spots into the redo list | — | `reviews/weekly/` note |

### Week 6 — Interview mode · unseen problems beyond NeetCode 150 · full loops every day
**Hours: 44** | **Topics: DS-7, DS-8, DS-10, DS-13, DS-14, DS-16, DS-19, DS-20, DS-17, DS-25, DS-6, DS-28, DS-31, DS-26, DS-3, DS-12, SD-13, SD-15, SD-26, SD-10, SD-16, SD-27, IC-5, IC-6, BH-6**

| Day | Slot | Focus | Resource | Output |
|-----|------|-------|----------|--------|
| Sat | 09:00–11:30 | Beyond NeetCode 150 — timed mixed set — binary search and stacks (DS-8) (DS-7). Solve LC-34, LC-162, LC-1011, LC-735, LC-402 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new; 20 min cap now, interview pace | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sat | 12:00–13:30 | Rapid fire — 20 questions drawn from CS-1 … CS-9, 2 minutes each, recorded on your phone; replay and fix | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sat | 14:30–16:30 | Timed full design, 45 min, no notes: URL shortener (SD-13). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sat | 17:00–18:00 | Mock interview with Claude — LLD round, 45 min | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Sat | 18:30–19:30 | Apply IC-4 — follow up on every open process; 5 new applications | Topic lectures | `trackers/progress.md` applications table |
| Sun | 09:00–11:30 | Beyond NeetCode 150 — timed mixed set — linked lists and trees (DS-13, DS-14) (DS-10). Solve LC-142, LC-148, LC-116, LC-113 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new; 20 min cap | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Sun | 12:00–13:30 | Rapid fire — 20 questions from QA-1 … QA-6 | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Sun | 14:30–16:30 | Timed full design, 45 min: chat system (SD-15). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Sun | 17:00–18:00 | Mock interview with Codex — AI-assisted coding round, 60 min (AI-6) | Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Sun | 18:30–19:30 | Story BH-6 — final pass over all stories: each under 2 minutes, each with a number | Story template | `trackers/behavioral.md` story row (STAR, with a number) |
| Mon | 09:00–11:30 | Beyond NeetCode 150 — timed mixed set — heaps and graphs (DS-19) (DS-16). Solve LC-767, LC-692, LC-1642, LC-785 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new; 20 min cap | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Mon | 12:00–13:30 | Rapid fire — 20 questions from AI-1 … AI-6 | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Mon | 14:30–16:30 | Timed full design, 45 min: telemetry ingestion, presented as if to a hiring panel (SD-26). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Mon | 17:00–18:00 | Mock interview with a human on Pramp or interviewing.io — coding round | Mock platform | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Mon | 18:30–19:30 | Apply IC-4 — 5 applications; prepare 'why this company' for every scheduled interview | Topic lectures | `trackers/progress.md` applications table |
| Tue | 09:00–11:30 | Beyond NeetCode 150 — timed mixed set — BFS, backtracking, greedy (DS-17, DS-25) (DS-20). Solve LC-752, LC-216, LC-1029, LC-1004 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new; 20 min cap | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Tue | 12:00–13:30 | Rapid fire — CS-9 SQL: 8 problems timed | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Tue | 14:30–16:30 | Timed full design, 45 min: distributed rate limiter (SD-10). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Tue | 17:00–18:00 | Mock interview with Claude — SDET round, 45 min (QA-2, QA-5) | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Tue | 18:30–19:30 | Story IC-6 — offer and negotiation: know your number, your notice period answer, competing offers | Topic lectures | `notes/interview/` note |
| Wed | 09:00–11:30 | Beyond NeetCode 150 — timed mixed set — DP (DS-31, DS-26) (DS-28). Solve LC-279, LC-740, LC-583, LC-1288 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new; 20 min cap | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Wed | 12:00–13:30 | Rapid fire — weakest 20 questions from `trackers/weak-areas.md` | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Wed | 14:30–16:30 | Timed full design, 45 min: news feed (SD-16). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Wed | 17:00–18:00 | Mock interview with Codex — system design round, 45 min | Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Wed | 18:30–19:30 | Apply IC-4 — 5 applications; follow-ups | Topic lectures | `trackers/progress.md` applications table |
| Thu | 09:00–11:30 | Beyond NeetCode 150 — final timed mixed set (DS-6, DS-12) (DS-3). Solve LC-454, LC-904, LC-901, LC-1834 in Python — 25 min cap each, say the approach and complexity out loud before typing; then rewrite the two hardest in C++. Lecture only if a pattern is new; 20 min cap | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Thu | 12:00–13:30 | Rapid fire — 20 random questions from all areas | Topic lectures | the topic note: 5-minute spoken answer + the 10 questions answered aloud |
| Thu | 14:30–16:30 | Timed full design, 45 min: job scheduler (SD-27). One lecture, then sketch it yourself on paper in 45 min: requirements, numbers, API, data model, diagram, two deep dives, what breaks at 100x | Topic lectures | `trackers/hld.md` row; design note with numbers and a diagram |
| Thu | 17:00–18:00 | Mock interview with Claude — full behavioural round (BH-6) | Claude | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Thu | 18:30–19:30 | Weekly review prep — list every company in process, next step, date | Topic lectures | `trackers/progress.md` applications table |
| Fri | 09:00–11:30 | Mock loop — coding round with Claude (2 unseen mediums, 45 min, Python), then system design round with Codex (45 min) on this week's topics | Claude / Codex | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 12:00–13:30 | Redo cold every problem you missed or were slow on this week, no notes; add repeat misses to `trackers/weak-areas.md` | LeetCode | `trackers/dsa.md` row per problem: minutes, first try Y/N, pattern |
| Fri | 14:30–16:00 | Mock interview with a human — Pramp or interviewing.io; behavioural or coding | Mock platform | `trackers/mocks.md` row: round, score 1-4, the one thing to fix |
| Fri | 16:30–17:30 | Weekly review — fill `reviews/weekly/`, update `trackers/progress.md` and `trackers/weak-areas.md`, move next week's weak spots into the redo list | — | `reviews/weekly/` note |

