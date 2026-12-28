# Episode 06 — Assessment

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Date** | First half: 2026-12-25 to 2026-12-27. Second half: 2026-12-28 |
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

---

# Second half (plan session s06, 2026-12-28)

## 6. Recall (3.5/4)

1. JSON vs Python object. → Half right: `null` / `None` and "JSON is for communication", but said the LLM returns the object. It sends JSON text; Pydantic makes the object.
2. A required `phone_number: str`. → Right.
3. Cut-off reply. → Right.
4. Cheaper per token, dearer per call. → Right, reasoning tokens included.

## 7. Coding: the matcher

- **Learner's own ideas:** `prompts.py`, `config.py`, `input.py`, one shared client file, a folder for the classes, and "check the 3 years before calling the LLM".
- **Written by the learner:** both parsers made reusable, `MatchResult`, `match_resume`, `meets_minimum_experience`, and the 5 blanks of the retry loop.
- **Bugs found in review:** `>` instead of `>=` (exactly 3 years was rejected); a job with no minimum rejected everyone; a function changed but not the line that calls it.
- **From the tutor:** the shared `ask_llm`, the structure of the retry loop, small fixes.
- **Couldn't write** the retry loop from a description: `try / except`, `continue` and `raise` were new.

Tested: score 88 in repeated runs; cut-off and refusal cases simulated, all four outcomes right.

## 8. Reflection

Learner's words, shortened.

**Most useful:** This was more of the revision point of view: connecting the dots, how exactly the call should happen, and which fields we look for.

**Shaky:** The concepts are okay. The one-liners. And the code: `from package import class`, package in small letters, class in capitals; where exactly the objects are. "I remember it, I have coded it, but I keep forgetting it."

**Confidence (1–5):** 3 for the mini project
