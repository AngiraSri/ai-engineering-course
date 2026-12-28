# Week 1 — Review

| | |
|---|---|
| **Episodes covered** | 01–06, plus choosing a model |
| **Date** | 2026-12-28 |

## 1. What this week covered

One LLM call, built up piece by piece: key and client, roles, tokens, model choice, typed output, then a small app that
matches a resume to a job and handles a bad reply.

## 2. Whole-picture questions (4 right, 3 mostly right)

| # | Question | Result |
|---|---|---|
| 1 | Why does a chatbot forget, and who fixes it? | Right |
| 2 | What does the system message do; is it a security lock? | Right. "It's an ask, it doesn't enforce anything" |
| 3 | Does temperature 0 mean correct? | Right |
| 4 | 7 tokens typed, 24 billed | Mostly: right parts, but mixed in reasoning tokens, which are output |
| 5 | What does Pydantic check? | Mostly: also types and `Literal` (from `typing`); never truth |
| 6 | Why does code check the 3 years? | Half: cost is right; the main reason is an exact, testable answer |
| 7 | Why not retry a refusal with more tokens? | Right |

## 3. Blank page: one basic LLM call

[blank_page.py](episode-06-mini-project/code/blank_page.py). Round 1 (not timed): whole structure right, 6 slips, didn't run.
Round 2 (3:17): all but the imports. Round 3 (about 3:00): runs. Hints were used in rounds 2 and 3.

**Integration build:** the mini project, [matcher.py](episode-06-mini-project/code/matcher.py).

## 4. Where I stand

**Solid:** statelessness, roles, temperature, cut-off replies, optional fields, choosing by cost per call.
**Shaky:** import lines, `load_dotenv()`, where `usage` sits, `try / except`, saying it in one line.
**Confidence for the week:** 3
