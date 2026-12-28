# Episode 06 — First AI mini project

| | |
|---|---|
| **Week** | 1 |
| **Date** | First half 2026-12-25 to 2026-12-27 (plan session s05). Second half 2026-12-28 (plan session s06) |
| **Source notes** | [source-notes.md](source-notes.md) ([video](https://www.youtube.com/watch?v=9Ojj6tTYI9c)) |
| **Code** | [code/job_parser.py](code/job_parser.py), [code/resume_parser.py](code/resume_parser.py), [code/matcher.py](code/matcher.py), [code/llm_client.py](code/llm_client.py) |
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

---

# Second half: matching, and the unhappy path

```
job text    -> parse_job()    -> JobD   --+
                                          +-> 3 years? (code) -> match_resume() (LLM) -> MatchResult
resume text -> parse_resume() -> Resume --+
                    every call goes through ask_llm()
```

### A score needs reasons
A score alone can't be checked. `MatchResult` holds matching skills, missing skills, a verdict, then the score. The score is
last because the model writes fields in order: evidence first *(not in the video)*.

### Exact rules in code, judgement to the LLM
`5.0 >= 3` has one right answer: free, testable, the same every time. "How relevant is this work?" is for the model.
Test the edges: exactly equal, just below, missing.

### A function receives what it needs
`match_resume(job, resume)`, not a function that fetches both. 1 job and 5 resumes: 11 calls instead of 15.

### Importing a file runs it
`def` only saves a function; a call at the left edge runs on import. `if __name__ == "__main__":` keeps that part for when
the file is run directly.

### When the reply is cut off *(not in the video)*
- `.create()`: check `response.choices[0].finish_reason` yourself.
- `.parse()`: the SDK raises `LengthFinishReasonError` instead of returning a reply, so catch it with `try / except`.
- Double the limit, try again a few times, then raise a clear error. Every try is billed.
- A refusal gives `parsed = None`. Don't retry with a bigger limit: room doesn't change the decision.

## Where this is in my work
- Library Signals `batch_synthesis.py`: `RelevanceResult` holds a score, `is_relevant` and a reason.
- `debate_summary.py`: if `stop_reason` is `max_tokens`, it saves nothing, after cut summaries were cached for good (INST-13078).

## Gotchas, second half
- **Run from the wrong folder:** `Failed to spawn: program not found`. `uv` looks in the current folder.
- **An empty `if` block is a syntax error.** Delete the `if` line too.
- **Changed what a function returns, not the line that calls it:** `AttributeError: ... no attribute 'choices'`.
- **A description must say what to leave out.** `missing_skills` listed optional skills until it did.
