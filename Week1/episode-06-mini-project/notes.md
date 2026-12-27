# Episode 06 — First AI mini project (first half)

| | |
|---|---|
| **Week** | 1 |
| **Date** | First half 2026-12-25 to 2026-12-27 (plan session s05). Second half: plan session s06 |
| **Source notes** | [source-notes.md](source-notes.md) ([video](https://www.youtube.com/watch?v=9Ojj6tTYI9c)) |
| **Code** | [code/job_parser.py](code/job_parser.py), [code/resume_parser.py](code/resume_parser.py) |
| **Assessment** | [assessment.md](assessment.md) |

The learner built the homework before seeing the solution, and skipped the first half of the video: its two new ideas
were taught during the build.

## The whole picture

```
prompt + text + class  ->  .parse()  ->  JSON (the filled form)  ->  Pydantic  ->  Python object
                                         what the model sends        the check     message.parsed
```

Both texts become objects first, so code can compare skills with skills and years with years.

## Concepts

### JSON or a Python object?

| | JSON | Python object |
|---|---|---|
| What | text in a fixed format | a value in my program's memory |
| Used for | sending, saving, printing | working with it: `resume_object.skills` |
| Empty value | `null` | `None` |
| Convert | `Resume.model_validate_json(text)` makes an object | `resume_object.model_dump_json()` makes JSON |

### Optional fields
`phone_number: str | None = None`. Without it the model must fill the box, so it may invent a value.
Tested on a job text with no experience in it, 3 runs each: `int` gave `0` every time, `int | None` gave `None` every time.
The question to ask is "will it always be there?", not "do I need it?".

### A class inside a class
One class for one job (`Experience`), then `experiences: list[Experience]` in `Resume`.

### The class is part of the prompt
- A fact with no field gets dropped or put in the wrong one: "At least 3 years of experience" landed in `required_skills`.
- The prompt asks, the class enforces. If they disagree, the class wins.
- `Field(description="...")` explains one field. The system prompt holds the task and the rules.

### Reading a Python error
1. Bottom line = **what** went wrong.
2. Lowest line from **my** file = **where** (skip `.venv` and `Python\Lib`).
3. Trace the bad value back to where it was made.

No error but a wrong result: print what went in and what came out.

### Python names
`snake_case` for variables, functions and fields; `PascalCase` for classes; `ALL_CAPS` for constants. Functions start with a verb.

## Gotchas and mistakes

- **`messages=list[...]`** describes a list type; `messages=[...]` is a list.
- **`"system_prompt"` in quotes** sent the word, not the prompt, and `JOB_TEXT` wasn't sent. The model replied with a random email.
- **No `response_format`**: `parsed` is `None`, with no error.
- **Total years as `str`**: `"5" >= 3` is a TypeError and `"10" >= "3"` is False. Use `float`.
- **Renamed a constant in one place only**: `NameError`. Run it after every change.
- **The model doesn't know today's date.** For "2023 to Present", put `date.today()` in the prompt with an f-string.
