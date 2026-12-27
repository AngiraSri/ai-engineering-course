# Ep 06 — source notes (from the lecture transcript)

**Video:** "Ep 06: Our First AI Mini Project", Padho with Pratyush, about 54 min —
https://www.youtube.com/watch?v=9Ojj6tTYI9c

Claude read the full transcript (Hindi, auto captions) on 2026-12-25 and wrote these notes in English. Not the
learner's notes, and not a verbatim copy. Split over two plan sessions: s05 = 0:00–27:00, s06 = 27:00–54:00.

## The project: a resume evaluator

One job description + a folder of resumes (PDF / Word) → a 0–100 score with reasons for each → top 2 and bottom 2.

## First half (plan session 5): design

- **0:00–5:02 Intro.** The homework idea, why videos aren't daily, praise for those who built it. Nothing technical.
- **5:02–12:42 Part 1, the job description.** Don't compare raw text with raw text; turn it into JSON first. Class
  `JobD`: role, required skills, preferred skills, minimum experience, education, responsibilities. System prompt: "you
  are an expert HR assistant" + schema. User prompt: the pasted job text. `json_object` → `json.loads` → `JobD(**data)`.
- **12:42–19:10 Part 2, the resume class.** Resumes vary, so fields can be missing (`= None`). An `Experience` class
  first (company, role, duration, description, skills used), then `Resume` holds a **list of `Experience`**. Total years
  isn't written on a resume: the model has to work it out.
- **19:10–22:40 Part 3, reading files.** `read_pdf`, `read_docx`, and `read_resume`, which picks one by file suffix and
  returns None for anything else.
- **22:40–25:46 Part 4, parsing.** Loop over the folder: file → text → `parse_resume(text)` → `Resume`. Same pattern as Part 1.
- **25:46–27:00 Part 5 starts.** `MatchResult`: a score (0–100) and details.

## Second half (plan session 6): scoring and the code

- **27:00–30:44** Why details as well as a score: HR must see why. `final_score(job, resume)`: one user prompt, no system
  prompt; asks for name, matching skills, missing skills, percentage, short verdict.
- **30:44–32:17** Recap of the five parts.
- **32:17–42:29 Code walkthrough** (about 300 lines, shown, not typed). Prompt rules: don't return the schema itself,
  don't invent information, null if not mentioned. Word files: read tables too, or education is lost.
- **42:29–47:35 Rate limits.** `time.sleep(5)` after each of the two LLM calls per resume.
- **47:35–52:14 Results.** Sort by score, print best and worst two, compare the reasons with the actual resumes.
- **52:14–54:12** Close.

## Currency check (tutor, 2026-12-25; from reading, not yet run)

- **The design still holds.** Text → typed data → compare → score is a common pattern.
- **Use `.parse()` with the class** instead of `json_object` + schema in the prompt (learned in Ep 05).
- **`details: dict` should change for `.parse()`:** an enforced schema needs named fields, so give `MatchResult` real
  fields (matching_skills, missing_skills, verdict). Also clearer to read. To confirm when we run it.
- **`sleep(5)` is a crude fix.** Production code retries with a growing wait when it gets a 429.
- **The score isn't a measurement.** The model picks the number, so it can change between runs. Second half.
- **Unhappy path missing:** the lecture never checks `finish_reason` or a failed validation. That is session 6's build.
- **Model:** `gpt-6-luna` with `max_completion_tokens`, no `temperature=0`.

## Our deviation

**Invented resumes only.** Real ones hold names, phones and emails, and this is a company laptop. No real resumes in
the repo either: it is pushed to GitHub.
