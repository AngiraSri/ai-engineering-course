# Plan session 3 — Choosing a model

| | |
|---|---|
| **Week** | 1 (reading session, no episode) |
| **Date completed** | 2026-12-24 |
| **Sources** | [Anthropic models overview](https://platform.claude.com/docs/en/about-claude/models/overview), [OpenAI models](https://developers.openai.com/api/docs/models), [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations), read 2026-12-24 |
| **Code** | [code/compare_models.py](code/compare_models.py) |
| **Assessment** | [assessment.md](assessment.md) |

## Concepts

### Pick the cheapest model that is good enough
Trade-off: quality, speed, cost. Picture: the head chef can chop onions, but you don't pay head-chef wages for it.

```
Hard, open-ended job     -> big model    better, slower, costly
Short, fixed, repeated   -> small model  good enough, fast, cheap
```

Order of work: small model on real examples → improve the prompt → only then move up. One app can use both.

### Compare cost per call, not price per token
Same comment, one-word answer, 2026-12-24:

| Model | Price in / out (per 1M) | Input | Output | of which hidden thinking | Cost |
|---|---|---|---|---|---|
| gpt-4o-mini | $0.15 / $0.60 | 32 | 1 | 0 | $0.00000540 |
| gpt-6-luna | $0.10 / $0.50 | 31 | 34 | 24 | $0.00002010 |

Luna is cheaper per token and cost about 4 times more. It is a **reasoning model**: hidden thinking is billed as output.
"Reasoning" and "big" are different things: Luna is a small model that reasons.

### The cap includes the thinking
Luna with `max_completion_tokens=20`: empty reply, `finish_reason = length`, 4 out of 4 runs. The thinking used all 20.

### Models get retired
`gpt-4o-mini` shuts down on **2027-01-14**; OpenAI's suggested replacement is `gpt-6-luna`. Keep the model name in one
place, and test again after changing it: the new model refused two of our old settings.

| Setting | gpt-4o-mini | gpt-6-luna |
|---|---|---|
| `max_tokens` | works | 400 error: use `max_completion_tokens` |
| `max_completion_tokens` | works | works |
| `temperature=0` | works | 400 error: only the default (1) |

## Where this is in my work

Covered in the session; kept out of this repo on purpose.

## Gotchas and mistakes

- **Global instead of the parameter, second time** (Ep 04, now `COMMENT` instead of `prompt`). No error; it worked only
  because the same text was passed.
- **`5.4e-06` is `0.0000054`.** Print with `:.8f`.
- **`uv run` finds the project from the terminal's folder**, not the script's. From another folder: `No module named 'dotenv'`.
