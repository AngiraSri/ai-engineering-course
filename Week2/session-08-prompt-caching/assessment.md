# Plan session 8 — Assessment

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Date** | 2026-12-30 |
| **Notes** | [notes.md](notes.md) |

Answers are the learner's own, given in chat, shortened here without changing meaning.

## 0. Warm-up: retry loop from a plan in words, no blanks

Round 1, 5 minutes: imports, client and structure right; time ran out before the `except` body. Slips: `into` and no colon in the
`for` line, `completion`, a missing comma, result not saved, no `response_format`. Round 2, 3:16 with hints: all fixed except the
`for` line, fixed after review. `.parsed` right this time.

## 1. Recall (2/2)

1. Token: numbers the LLM sees from the text; matters for billing and for limits. → Right. Sharper: a small piece of text.
2. System prompt and 20 messages: sent 20 times, once per call. → Right. Name the reason: stateless.

## 2. During the lesson

- Zero cached tokens on a 1,947-token prompt: guessed the 1,024 minimum. → Wrong here; the first line changed. Also asked which field shows it.
- Order of four pieces: B C A D. → Half right: B C D A. The "why" was left out.
- After 2 hours: cache is 0, the model remembers nothing. → Right.
- Thought caching lowers the number of tokens. → Corrected: same tokens, lower price. Restated correctly afterwards.
- `[system] + [Q1, reply1] + [Q2]`: 4 items, accepted. → Right.
- History without the assistant replies: the model can't tell what "the second one" is. → Right, with the reason.

## 3. Coding challenge: `code/cache_demo.py`

`build_good()` and `show_usage()` written by the learner; the rest by the tutor. `show_usage()` right first time. `build_good()` had
the right order, but `[now]` was plain text in the list (400 error). Fixed after one round of hints.

## 4. Quiz (3.5/4)

1. Customer name on the first line: the start changes, so no cache hit; system prompt first, name after. → Right.
2. Caching for a full context window: no, it makes a chat cheaper, not shorter; trim or summarise. → Right.
3. Same prompt once a day: no, the cache has expired. → Right.
4. Cut-off with `.parse()`: retry with a higher limit once or twice, then stop with a clear error. → Right on what to do. Missing: it raises `LengthFinishReasonError`.

## 5. Reflection

In the [journal](../../LEARNING_JOURNAL.md). **Confidence (1–5):** 3–3.5
