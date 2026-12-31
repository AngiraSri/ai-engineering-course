# Episode 10 (plan session 10): Assessment

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Date** | 2026-12-31, second session of the day |
| **Notes** | [notes.md](notes.md) |

Answers are the learner's own, given in chat, shortened here without changing meaning.

## Warm-up 5: retry loop from a plan in words

Time ran out at 5 minutes; the retry logic was right: `.parse()`, `continue`, `raise` after the loop (the slips of warm-up 4 are gone).
Three slips: both messages in one `{ }`, model name parts swapped, returned `response` instead of `.message.parsed`. All fixed after one round of hints.
It still ended in the final error because the starting limit was too low for a 10-line answer (10 → 40 → 160); from 50 it works.

## During the lesson

- "Streaming will cut our bill": no, it doesn't lower cost or total time, it only feels faster. → Right. Missing: the tokens are the same.
- `extract()` or `write_reply()`: stream only the reply, because the user sees it; the other is input for the next step. → Right.
- Bank answer with a compliance check: don't stream; show a status line or a skeleton while waiting. → Right.
- Without `pieces.append(text)`: the words still show, but the full reply is nowhere for the next call. → Right.
- No `done` message: assume the connection dropped, offer a retry that replaces the half answer. → Right.
- The SSE idea was not clear at first ("I did not able to picturize it"); a step-by-step table fixed it. Path in own words: right.

## Coding challenge: `code/stream_reply.py`, 4 blanks

First try in 2:07 of 5 minutes: 1 of 4 (`pieces` for `stream`, `draft` for `delta`, `chunk` for `text`). Then 3 of 4; the loop line was
`stream.choices[0].message.stream`, and the learner asked which object `stream` lives in. It is a plain variable. Right after that. Runs.

## Quiz (4/4)

1. Better: time to first token. Same: tokens, so cost. → Right. Could add: total time.
2. Goa chatbot stream; nightly job don't; JSON for code don't. → All right. For the nightly job the main reason is that nobody is watching.
3. Empty screen, 0 characters: loops over `pieces`, which is empty. → Right (it's a list, not a string).
4. "Stream everything": no, only where the output needs no check. → Right, half the rule; the other half (a person is reading) was given in 2c.

## Reflection

In the [journal](../../LEARNING_JOURNAL.md). **Confidence (1–5):** 3
