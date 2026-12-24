# Episode 05 — Pydantic + JSON (structured output)

| | |
|---|---|
| **Week** | 1 |
| **Date completed** | 2026-12-24 (plan session s04, second session of the day) |
| **Source notes** | [source-notes.md](source-notes.md) ([video](https://www.youtube.com/watch?v=j7Re_09T-co)) |
| **Code** | [code/theme_extractor.py](code/theme_extractor.py) |
| **Assessment** | [assessment.md](assessment.md) |

## Concepts

### Why structured output
In a real product, code reads the reply, not a person. Free text has to be picked apart; JSON has named fields.

### Pydantic is the checker
Picture: a visitor form and a guard at the gate.

```
reply -> JSON (the filled form) -> Pydantic (the guard) -> your code
         has named boxes           are the boxes right?    safe to use
```

`json.loads` only says "valid JSON". Pydantic checks fields, types and allowed values (`Literal`), and gives an object.

| Reply | Result |
|---|---|
| Field missing, or a value not in `Literal` | Fail, with the reason |
| Text around the JSON ("Sure! Here is...") | Fail: not JSON |
| Extra field | Pass: ignored by default |
| Right shape, wrong content | **Pass**: it checks shape, not truth |

### Two ways to ask

| | `json_object` (in the video) | `.parse()` (not in the video) |
|---|---|---|
| Call | `create(..., response_format={"type": "json_object"})` | `parse(..., response_format=Theme)` |
| Promises | valid JSON | valid JSON **and** my fields |
| Schema | in the prompt, a request | sent to the API, enforced |
| Read it | `Theme.model_validate_json(message.content)` | `message.parsed`, already a `Theme` |

Still possible with `parse()`: cut off by the cap (raises `LengthFinishReasonError`), a refusal (`parsed` is `None`),
and untrue content.

### When the check fails
Retry once or twice, sending the error back. Still bad: log it and leave it out. Never save bad data. A prompt fix is a
developer's job later, when the logs show the same failure repeating.

## Where this is in my work

Covered in the session; kept out of this repo on purpose. The idea it led to is on the work board.

## Gotchas and mistakes

- **`sentiment: str` accepts "angry".** Use `Literal` for a fixed set; it is also case-sensitive (`Negative` fails).
- **A field called `name` came back as "Ravi"**, the customer. Vague field, vague prompt: say what each field holds.
- **Two system messages.** The comment was sent as `system` instead of `user`. No error.
- **The prompt and the schema must agree** (`Positive` in the prompt, `positive` in the schema).
