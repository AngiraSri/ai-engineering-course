# Ep 05 — source notes (from the lecture transcript)

**Video:** "Ep:05-Pydantic+JSON", Padho with Pratyush, about 40 min —
https://www.youtube.com/watch?v=j7Re_09T-co

Claude read the full transcript (Hindi, auto captions) on 2026-12-24 and wrote these notes in English. Not the
learner's notes, and not a verbatim copy.

## What the lecture says, by timestamp

- **0:00–2:50 Intro and homework.** Homework: a resume matcher (resume + job description → % match).
- **2:50–6:55 The problem.** So far we printed the reply and a human read it. In a real product, other code reads it,
  maybe a million times a day, and free text is hard for code to read.
- **6:55–13:55 Customer complaint email.** We want name, email, phone and issue. The model adds chat around them
  ("Sure, let me help"), so the next developer has to pick the values out of a paragraph.
- **13:55–18:45 JSON.** An old, common format for sharing data between programs: named fields, easy for code and people.
- **18:45–20:55 The watchman's diary.** "Pratyush came at 2 in car DL…" (unstructured) against two columns, name and
  number plate (structured).
- **20:55–28:35 Pydantic, on paper.** A class that inherits `BaseModel` lists the fields and types. Get its schema with
  `model_json_schema()`, set `response_format` to `json_object`, and put the schema in the system prompt.
- **28:35–32:40 Demo without structure.** The right facts, wrapped in an intro line and `**` marks.
- **32:40–36:50 Demo with structure, two errors.** (1) Forgot `(BaseModel)`: no `model_json_schema`. (2) The word
  "json" must appear in the messages when using `json_object`.
- **36:50–38:50 Reading it.** Extra details (address, girlfriend) are ignored. `json.loads(raw)` → `Ticket(**data)` →
  `ticket.name`.
- **38:50–39:50 Homework again.**

## Currency check (tutor, tested 2026-12-24 on gpt-4o-mini and gpt-6-luna)

- **Works as taught** on both models, including the "word json" error.
- **`json_object` guarantees valid JSON, not your fields.** The schema in the prompt is only a request.
- **Newer and safer:** `client.chat.completions.parse(..., response_format=Ticket)`. The API enforces the schema and you
  get a `Ticket` object back in `message.parsed`. Works on both models. We learn the lecture's way first, then this.
- **Shorter:** `Ticket.model_validate_json(raw)` replaces `json.loads` + `Ticket(**data)`.
- **`json.loads` gives a dictionary:** `data["phone"]`, not `data.phone` as drawn on the board. The dot works on the
  Pydantic object.
- **Promised in the description, not taught:** `Literal` types and handling validation errors. We cover both.
- **`temperature=0`** for extraction (description): fine on gpt-4o-mini, rejected by gpt-6-luna.
