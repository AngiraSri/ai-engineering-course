# Course Progress

Single source of truth for where I am in the course.
Updated at the end of every episode (step 10 of the [workflow](LEARNING_GUIDE.md#4-the-per-episode-workflow)).

**Status legend:** ✅ Complete · ✅* Complete with deferred follow-ups · 🔄 In progress · ⬜ Not started
**Confidence:** 1 = lost · 2 = shaky · 3 = could follow along · 4 = solid · 5 = could rebuild from scratch
**Assessment tier:** 0 = concept check only · 1 = + coding challenge · 2 = + debugging challenge

Confidence is rated *after* the coding challenge, never before — see [LEARNING_GUIDE.md §5](LEARNING_GUIDE.md#5-the-episode-assessment).

---

## At a glance

| | |
|---|---|
| **Episodes completed** | 9 |
| **Current episode** | ⬜ Next: plan session 11, reading on errors, retries and rate limits (Ep 08 comes at session 13). Ep 09 and Ep 10 finished 31 Dec 2026. Use `gpt-6-luna`: `gpt-4o-mini` shuts down 2027-01-14 |
| **Course length** | 8 weeks, ~40–45 episodes |
| **Started** | 2026-08-01 |

---

## Where I am

**Level now: Beginner** (2026-12-28). A level changes on evidence, not on time passed.

| Level | I'm there when I can | Expected | Status |
|---|---|---|---|
| **Beginner** | Write a typed LLM call and fix its errors with a few hints | Month 1 | 🔄 now |
| **Intermediate** | Build a small RAG app and a simple agent mostly unaided, and explain the choices | End of month 3 | ⬜ |
| **Advanced** | Evaluate, secure and deploy an LLM app, and design one on a whiteboard | End of month 5 | ⬜ |
| **Interview-ready** | Show one complete project and answer the Q&A sheet aloud without notes | Month 6 | ⬜ |

**Can do now:** a typed call with `.parse()`, nested classes, optional fields, reading a traceback, chaining three calls into a small app; the basic call from a blank page with a few hints.
**Not yet:** that call without hints; the retry loop from memory (30 Dec: from a plan in words, about 6 slips, runs after hints); building the chat history; nested types such as `list[Literal[...]]` without help.

---

## Week 1 — Foundations & Setup

| Ep | Title | Status | Tier | Confidence | Notes | Assessment |
|---|---|---|---|---|---|---|
| 01 | Course Intro + Tech Stack Setup | ✅ | 0 | 4 † | [notes](Week1/episode-01-intro-setup/notes.md) | [assessment](Week1/episode-01-intro-setup/assessment.md) |
| 02 | Understand Your First LLM Call | ✅* | 2 | 4 | [notes](Week1/episode-02-first-llm-call/notes.md) | [assessment](Week1/episode-02-first-llm-call/assessment.md) |
| 03 | System Role + Temperature | ✅* | 1 | 3–4 | [notes](Week1/episode-03-system-role-temperature/notes.md) | [assessment](Week1/episode-03-system-role-temperature/assessment.md) |
| 04 | Tokens explained | ✅* | 1 | 3–3.5 | [notes](Week1/episode-04-tokens/notes.md) | [assessment](Week1/episode-04-tokens/assessment.md) |
| — | Reading: choosing a model (plan session 3) | ✅ | 1 | 3.5 | [notes](Week1/session-03-choosing-a-model/notes.md) | [assessment](Week1/session-03-choosing-a-model/assessment.md) |
| 05 | Pydantic + JSON | ✅ | 1 | 3–3.5 | [notes](Week1/episode-05-pydantic-json/notes.md) | [assessment](Week1/episode-05-pydantic-json/assessment.md) |
| 06 | First AI mini project | ✅ | 1 | 3 | [notes](Week1/episode-06-mini-project/notes.md) | [assessment](Week1/episode-06-mini-project/assessment.md) |

† Self-rated 4, with a documented split: **4 mechanical / 3 conceptual**. The conceptual items are on the [revisit list](LEARNING_JOURNAL.md#revisit-list) and will be re-checked in the Week 1 review.

**Week 1 review:** ✅ 2026-12-28, confidence 3 — [review](Week1/week-1-review.md)

---

## Week 2 — LLM fundamentals (continued)

| Ep | Title | Status | Tier | Confidence | Notes | Assessment |
|---|---|---|---|---|---|---|
| 07 | Prompt engineering | ✅ | 1 | 3 | [notes](Week2/episode-07-prompt-engineering/notes.md) | [assessment](Week2/episode-07-prompt-engineering/assessment.md) |
| — | Reading: prompt caching (plan session 8) | ✅ | 1 | 3–3.5 | [notes](Week2/session-08-prompt-caching/notes.md) | [assessment](Week2/session-08-prompt-caching/assessment.md) |
| 09 | Prompt chaining (plan session 9) | ✅ | 1 | 3 | [notes](Week2/episode-09-prompt-chaining/notes.md) | [assessment](Week2/episode-09-prompt-chaining/assessment.md) |
| 10 | Streaming (plan session 10) | ✅ | 1 | 3 | [notes](Week2/episode-10-streaming/notes.md) | [assessment](Week2/episode-10-streaming/assessment.md) |

---

## Course roadmap

The eight themes below come from the Episode 01 overview. Episode-level detail is filled in as each lecture is provided — the course has not published a full episode list up front.

| Week | Theme | Status |
|---|---|---|
| 1 | Setup & LLM fundamentals | ✅ |
| 2 | LLM fundamentals (continued) | 🔄 |
| 3 | RAG & document Q&A | ⬜ |
| 4 | AI agents & autonomous research agents | ⬜ |
| 5 | LangGraph (agent orchestration) | ⬜ |
| 6 | MCP (Model Context Protocol) servers | ⬜ |
| 7 | AI observability & evaluation | ⬜ |
| 8 | Deployment, fine-tuning & capstone project | ⬜ |

---

## Weak spots to revisit

Episodes rated **3 or below** land here automatically, so review targets are obvious at a glance.
See the [rolling revisit list](LEARNING_JOURNAL.md#revisit-list) for specific topics.

| Ep | Topic | Confidence | Revisited? |
|---|---|---|---|
| 03 | Writing the core LLM call from memory (concepts ~4, code ~3) | 3–4 | 🔄 Ep 04: structure right, fields needed hints |
| 04 | Core call plus text, finish reason and usage from a blank page | 3–3.5 | 🔄 24 Dec: hints needed in the warm-up, then all fields right unaided in `compare_models.py`. 28 Dec: blank page, structure right, 6 slips, runs after hints |
| 07 | Nested types (`list[Literal[...]]`); type against value; making an object from a class | 3 | ⬜ in the warm-ups |
| 06 | JSON vs Python object; retry loop with `try / except`; import lines | 3 | ⬜ in the warm-ups |
| 09 | Turning a clear plan into Python: `not`, `!=`, calling steps in order | 3 | ⬜ in the warm-ups |
| 10 | The streaming loop: `for chunk in stream`, `delta.content` | 3 | ⬜ in the warm-ups |

---

## Projects

Multi-episode applications live in [`projects/`](projects/README.md).

| Project | Status | Episodes drawn from |
|---|---|---|
| — | *none yet* | |
