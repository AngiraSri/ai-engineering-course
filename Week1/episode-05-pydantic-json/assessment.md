# Episode 05 — Assessment

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Date** | 2026-12-24 |
| **Notes** | [notes.md](notes.md) |

Answers are the learner's own, given in chat, shortened here without changing meaning.

## 0. Recall after the video (2.5/3)

Text needs hard parsing → Right. JSON makes it easy for code to read → Right. Pydantic creates the schema and reads and
writes JSON → Half right: missed that it **checks** the data.

## 1. Concept check: pass or fail? (2/3)

1. Extra `city` field: fail. → **Wrong:** passes, extras are ignored by default.
2. "Sure! Here is...": fail. → Right.
3. Correct fields, wrong sentiment: pass. → Right, but didn't notice the content was untrue.

## 2. Coding challenge: `code/theme_extractor.py`

First run worked: class, schema in the prompt, `response_format`, a cap added unasked, and no hints on field names.
Fixed after review: `sentiment` was `str`, not `Literal`; vague prompt gave the customer's name as the theme; the
comment was sent with the `system` role. All three fixed first try, with a much clearer prompt.

## 3. Final check (2/3)

1. `parse()` over `json_object`: the API gets the form, no schema in the prompt. → Right.
2. A reply fails in production: look at the error and correct the prompt. → Half right: that is the developer's fix later;
   the running code should retry, then log and leave it out.
3. Reliable data from an LLM: structured output and a clear prompt. → Half right: leaves out checking and what happens on failure.

**Whole picture restated by the learner:** right. One detail: `parsed` is a `Theme` object, not JSON.

## 4. Reflection

Learner's words, shortened.

**Most useful:** For the code it is difficult to deal with string format, that is why we must deal in JSON format. Pydantic helps us in doing this. It acts like a gatekeeper and checks the response from the LLM. It doesn't check if the content is correct, but it checks the format and any rules we describe. We have two ways: json_object, where we tell the schema in the prompt and have to validate it, and parse, where the API enforces the schema and we get the object of our class itself.

**Hardest / shaky:** Writing the code. And combining the whole concept from first to five: I don't know till what time I'll remember. We are slowly building the blocks, but how much I would remember, that is shaky to me.

**Confidence (1–5):** 3–3.5
