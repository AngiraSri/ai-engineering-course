# Episode 06 — Assessment

> **RESUME HERE (plan session s06, second half).** Both parsers work. Next: compare a `JobD` with a `Resume` and give a
> score with reasons, then add one check for a cut-off or unreadable reply. Start with a 2-minute recall that includes
> JSON vs Python object. Decide whether to watch 27:00–54:00 or teach it during the build.

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Date** | First half: 2026-12-25 to 2026-12-27 |
| **Notes** | [notes.md](notes.md) |

Answers are the learner's own, given in chat, shortened here without changing meaning.

## 0. Recall of Ep 02, 04 and 05 (2.5/3)

1. What the second call must send: system prompt, history, stateless. → Right.
2. Cut-off reply: `finish_reason` is `length`; don't save, retry. → Right. Added: change something before retrying.
3. Pydantic checks structure, not the value. → Half right: it also checks types and allowed values, but not truth.

Every part of every question was answered, which had been the repeat miss.

## 1. Coding: `code/job_parser.py`

Written alone, then debugged with the three-step method. Bugs fixed by the learner: `list[...]`, the quoted prompt, the
missing job text, a name changed in one place only. `response_format` was given by the tutor. After review:
`minimum_experience` added.

## 2. Optional fields (2.5/3)

1. `certifications: str` with none in the resume: the model fills in a random value. → Right.
2. Which fields are optional: phone only. → Half right: email too, because it may not be there.
3. `minimum_experience: int` with nothing in the text: the model fills it in; make it optional. → Right.

## 3. Coding: `code/resume_parser.py`

Worked when first checked: nested class, optional fields and a detailed prompt. 3 runs gave the same facts. Fixed after review:
`total_experience_years` was `int`, then `str`, now `float | None`; two names.

## 4. Final check

1. Whole picture: system prompt and text in, class as the form, structured output out. → Mostly right: named the class as
   an input, then replaced it with the system prompt. It's all three.
2. Why objects: comparing two texts in code is difficult. → Right.
3. When optional: when the value may be missing, or the model may invent one. → Right.

Asked by the learner: why `null` and not `None`, and what a Python object is compared with JSON.

## 5. Reflection

Learner's words, shortened.

**Most useful:** The model is sending us the JSON. We send the form with the help of the class, the model fills up that form and sends the JSON. And because we are using Pydantic and parsed, we get the Python object.

**Hardest / shaky:** Nothing as such. I'm learning right now, and maybe it's just that the confidence is not there.

**Confidence (1–5):** 3
