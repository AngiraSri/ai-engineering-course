# Plan session 3 — Assessment

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Date** | 2026-12-24 |
| **Notes** | [notes.md](notes.md) |

Answers are the learner's own, given in chat, shortened here without changing meaning.

## 0. Blank-page `ask()` plus three prints (carried over from Ep 04)

`../episode-04-tokens/code/blank_page.py`. Messages, call and return right from memory, no `var`. Needed hints for
field names: `max_limit`, `useages`, and `finish_reason` looked for on the response instead of `choices[0]`. Over 10 minutes.

## 1. Concept check (2.5/3)

1. Tagging 50,000 comments: small model, repetitive work. → Right.
2. Small 70%, big 95%: go to the big one, quality first. → Half right: first improve the small model's prompt and test again.
3. Names in config: models expire; change one place. → Right. Add: test again after the change.

## 2. Coding challenge: `code/compare_models.py`

All four TODOs written by the learner. Every response field right with no hints; cost maths right first time.
Fixed after review: `ask()` used the global `COMMENT`, not its parameter `prompt`; `limit` was unused (the TODO hadn't
asked for it, fair point).

**Prediction:** Luna costs less, cheaper on both input and output. → **Wrong:** about 4 times more, from hidden thinking tokens.

## 3. Final check (2/2)

1. Cap 20, empty reply: the thinking goes past the cap, `finish_reason` is `length`. → Right.
2. How do you choose a model: quality first, then speed and cost; try the lower models first and move up; compare the
   price per call, not per token, because of hidden reasoning tokens. → Right.

## 4. Reflection

Learner's words, shortened.

**Most useful:** Similar to how the input token is a combination of system prompt, input message, chat history and some metadata, the output token is a combination of the output, the hidden reasoning tokens if the model has reasoning, and some metadata. Second, how we choose the model: three parameters, quality, cost and speed. Start with the lower model, focus on the quality, keep improving the prompt, so that you have the balance of all three.

**Hardest / shaky:** Writing the code. I don't remember where exactly the things are, under which object it is present.

**Confidence (1–5):** 3.5
