# Episode 04 — Assessment

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Dates** | 2026-12-22 (concepts), 2026-12-23 (code) |
| **Notes** | [notes.md](notes.md) |

Answers are the learner's own, given in chat, shortened here without changing meaning.

## 0. `ask()` from memory (carried over from Ep 03)

All three Ep 03 errors fixed (name, indentation, model name). One new error: used C# `var` for variables (SyntaxError).

## 0b. Recall after the video

- **Token:** reusable words with a token assigned. → *Mostly right:* often part of a word.
- **Why not letters / words:** far too long / words outside the dictionary. → *Right.*
- **`max_tokens`:** input plus output. → **Wrong:** output only.
- **`finish_reason`:** says why the reply was truncated. → *Right.*

## 1. Concept check: tokens (3/3)

1. Bengaluru 1 token, Pratyush 3: depends on how common the word is, not its length. → Right.
2. Invented brand name: doesn't fail, breaks into reusable pieces, takes more tokens. → Right.
3. Names cost more than plain English: more tokens, billed per token. → Right.

**Learner's follow-up questions:** is the token list fixed per model (yes; the tokenizer splits, not the LLM); how is
that different from the context window (dictionary vs desk).

## 1b. Concept check: `max_tokens` / `finish_reason` (2.5/3)

1. 500 in, cap 100: doesn't fail, at most 600 billed. → Right.
2. Three-line summary: 60 can cut it, use about 300. → Half right: the prompt must ask for 3 lines; the cap is only
   the safety net.
3. Cached cut-off summary: no newer call reaches the LLM, so it never gets fixed; check the finish reason first. →
   Right, worked out without being taught caching.

## 1c. Recall at the start of day 2 (3/3)

Token, `max_tokens` (output only: yesterday's mistake fixed) and `finish_reason` (`stop` / `length`), all right from memory.

## 2. Coding challenge: `code/tokens_test.py`

**Predictions:** `length` at 20 → right. "Mostly `stop`" at 500, can't be sure → right, good reasoning. `prompt_tokens`
exactly 7 → **wrong:** 24.

**Result:** 20 → `length`, 24 / 20 / 44. 500 → `stop`, 24 / 201 / 225 (prompt / completion / total).

**How it was written:** all 6 TODOs written by the learner. The structure of `ask()` was right first time, no `var`.
Fixed from hints, about 16 minutes including a detour on tabs:
1. `TabError`: the editor inserted tabs on Enter, the given lines used spaces.
2. `.message.finish_reason` → `.finish_reason` sits next to `.message`.
3. Reply text: `.message` → `.message.response` → `.content.message` → `.message.content`.
4. Silent bug: `ask()` used the global `PROMPT`, not its own parameter `prompt`. Found from a hint.

## 3. Check after the run (2/2)

1. 1,000-token system message × 200 calls = 200,000 input tokens. → Right (the question was worded unclearly).
2. Cap 500, used 201: billed 201, the cap is only a limit. → Right.

## 4. Reflection (learner's words, shortened)

**Most useful:** the split between input and output tokens, and what a token is: a number mapped to a chunk of text.
Input = system message + user input + chat history + a small chat wrapper. `prompt_tokens`, `completion_tokens` and
`total_tokens` are under `usage`; `finish_reason` is part of `choices`.

**Hardest / shaky:** remembering which object holds what. "Why do I have to remember this?" Other APIs name it differently.

**Mistakes:** writing code from a blank page would still be difficult, but the other things are clear.

**Confidence (1–5):** 3–3.5

**Tutor note:** fair. Concepts ~4, writing the code ~3. In the restatement `stop` was once said for the cut-off case;
it is `length` (right in the recall and in the predictions), corrected in the session.

## Completion checklist

- [x] Concept checks answered
- [x] Coding challenge written and run
- [ ] Debugging challenge: n/a (tier 1)
- [x] `notes.md`, journal, progress, interview Q&A, study page
- [x] Committed and pushed

**Deferred:** next session starts with a blank-page `ask()` plus the three prints (text, finish reason, usage).
