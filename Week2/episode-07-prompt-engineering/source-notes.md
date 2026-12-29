# Ep 07 — source notes (from the lecture transcript)

**Video:** "Ep 07: Prompt Engineering in 30 mins", Padho with Pratyush, about 36 min —
https://www.youtube.com/watch?v=hveoP-ioP9I

Claude read the full transcript (Hindi, auto captions) on 2026-12-29 and wrote these notes in English. Not the
learner's notes, and not a verbatim copy.

## What the lecture says, by timestamp

- **0:00–2:50 Intro.** No degree or paid course needed: it means making a prompt clear instead of vague. Six parts.
- **2:50–6:10 Why, reason 1: stable answers.** The same question gives different answers each time. Fine for a person
  reading a chat; it breaks code that expects one of a few values (expects a fruit, gets "house").
- **6:10–9:32 Why, reason 2: limits.** A food-delivery support bot should not give relationship advice, write Python or
  share a staff member's phone number. A weak prompt allows all of it.
- **9:32–12:11 A bad prompt.** "This is a user complaint: my laptop is not working. Handle this." No clear job, no format.
- **12:11–13:20 The six parts.** Role, task, constraints, output format, zero / one shot (examples), fallback.
- **13:20–16:03 Role.** Give a domain or responsibility ("senior engineer responsible for reviewing code"). "You are a
  genius engineer" does not make the model smarter.
- **16:03–16:51 Task.** One clear action: classify the issue. Not solve it, not explain it.
- **16:51–18:18 Constraints.** The boundary: only billing, technical or return.
- **18:18–19:10 Output format.** One word, no punctuation, no story. JSON (Ep 05) is another output format.
- **19:10–20:50 Examples.** None = zero-shot, one = one-shot, several = few-shot. The model copies the pattern.
- **20:50–23:00 Fallback.** Unrelated issue: answer "other". Don't plan only for the happy path.
- **23:00–28:15 Code, bad prompt.** One function takes a prompt and returns the answer. Long replies, different each run;
  it even classifies "my girlfriend left me".
- **28:15–35:40 Add one part at a time.** Role: sounds like support. Task: names a category in a sentence. Constraint:
  picks from the three, but forces the girlfriend message into billing. Output format: one word. Example. Fallback:
  the unrelated message now gives "other".
- **35:40–36:00 Close.** Name these six parts in an interview.

## Currency check (tutor)

- **The six parts are still good practice.** Nothing here is out of date.
- **All in one user message in the video.** We put the fixed rules in the `system` message and the complaint in the `user`
  message (Ep 03).
- **"One word only" is a request, not a guarantee.** `Literal` with `.parse()` (Ep 05) makes the API enforce the category.
- **Not in the video:** delimiters around pasted text; a prompt limits a bot but is not a security lock (prompt injection);
  testing a prompt on several fixed inputs, not one.
- **"More examples is always better" is too simple.** Each one costs tokens on every call; a few varied ones usually do.
