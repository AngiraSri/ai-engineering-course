# Ep 04 — source notes (from the lecture transcript)

**Video:** "Episode 04: Tokens Explained", Padho with Pratyush, about 40 min —
https://www.youtube.com/watch?v=e7oU6ZCvRrw

Claude read the full transcript (Hindi, auto captions) on 2026-12-22 and wrote these notes in English. Not the
learner's notes, and not a verbatim copy.

## What the lecture says, by timestamp

- **0:00–2:00 The food cart.** A vendor prepares common items in advance (Maggi, eggs, tea). Someone asks for
  "chocolate egg Maggi": not ready-made, so he builds it from the common pieces. Tokens = common reusable pieces.
- **2:00–4:30 Why tokens exist.** Computers only handle numbers: text → numbers → model → numbers → text.
- **4:30–8:20 Attempt 1, a number per letter.** Works, but the input becomes far too long.
- **8:20–13:50 Attempt 2, a number per word.** Fails: names, slang, brands, typos and invented words are not in any
  dictionary, and the list never ends.
- **13:50–19:55 Tokens: the middle way.** Common words stay whole; rare words are split into known pieces, the way a
  child understands "walking" as walk + ing. "4 letters = 1 token" is not a rule: a long common word can be 1 token.
- **19:55–21:45 Billing.** You are charged per token, not per word. A rare 8-letter name can cost more than a common
  9-letter word.
- **21:45–25:20 Input + output.** 100 in + 200 out = 300 total. A cap on output cuts the answer off mid-way.
- **25:20–34:10 Debugging detour (skippable).** Naming the file `token.py` caused a circular import error; fixed by
  renaming it.
- **34:10–38:45 Demo.** Three prompts in a loop, printing `usage.prompt_tokens`, `completion_tokens`, `total_tokens`.
  "Hi" showed 37 prompt tokens.
- **38:45–40:10 `max_tokens` and `finish_reason`.** At 50, long answers end with `length`; "Hi" ends with `stop`.
  At 5000, all three end with `stop`.

## Currency check (tutor)

- **`max_tokens`:** OpenAI marks it deprecated in Chat Completions in favour of `max_completion_tokens`, and its
  reasoning models reject the old name. It still works with `gpt-4o-mini`. Follow the lecture, know the new name.
- **"Hi" = 37 tokens** is not spaces around the word, as the lecture guesses. The chat format wraps every message
  (role markers, and on some models a default system prompt), and that wrapper is counted.
- **`token.py` is not a "reserved name".** Python has a standard library module called `token`; a local file with the
  same name shadows it.
- **"Total tokens = what you pay"** is a simplification: output tokens are priced higher than input tokens.
- **The cap is a guillotine, not an instruction.** The model isn't told to be brief; it is cut off. For a short answer,
  ask for one in the prompt; use the cap as a safety net.
- **Not taught, though the description promises it:** dollar maths, Hindi vs English token counts, the context window.
