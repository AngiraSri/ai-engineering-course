# Episode 04 — Assessment (in progress)

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Started** | 2026-12-22 |

Answers are the learner's own, given in chat, shortened here without changing meaning.

## RESUME HERE

Stopped 2026-12-22 (tired) after both concepts, before writing code. Next, in this order:
1. Two-minute recall: what a token is, what `max_tokens` caps, what `finish_reason` tells you.
2. Learner fills the 6 TODOs in `code/tokens_test.py` (`ask()` from memory), after guessing: `finish_reason` at 20 and
   at 500, and whether `prompt_tokens` will be 7. (Answer, don't reveal early: it will be higher, because the system
   message and the chat wrapper count too.)
3. Reflection + confidence, then notes, journal, INTERVIEW_QA, study page, plan page.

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
