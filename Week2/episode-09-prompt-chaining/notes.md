# Episode 09 — Prompt chaining

| | |
|---|---|
| **Week** | 2 (plan session 9) |
| **Date completed** | 2026-12-31 (started 30 Dec) |
| **Source** | [video](https://www.youtube.com/watch?v=-aOdRksvZSo), [source notes](source-notes.md) |
| **Code** | [code/chain.py](code/chain.py), [code/steps.py](code/steps.py), [code/llm.py](code/llm.py), [code/warmup_4.py](code/warmup_4.py) |
| **Assessment** | [assessment.md](assessment.md) |

## Concepts

### What a chain is
One big task split into small LLM calls, one job each; each output feeds the next.
**Gains:** you can see every step's output, fix or retry one step, and use a cheaper model on easy steps.
**Costs:** more calls, slower, and an early mistake is carried forward.
**When:** several different jobs that depend on each other. One simple job (a polite translation) stays one prompt. The number of jobs decides, not the number of outputs.

### Debugging a chain
Start at the last step and check its input. Input right: that step is the problem. Input wrong: go back one step and repeat.

### Gates: a check between two steps
- A **fact** (present? 8 digits? empty list?): Python gate.
- **Quality** (polite? answers the problem?): LLM gate.

Before a retry, ask whether a retry can fix it. An empty result has two causes: the LLM missed it (retry, then a human), or it was never there (ask the customer).

```
email → extract → [GATE] ── valid ──→ write_reply
                    ├─ no 8-digit number in the email → ask the customer
                    └─ it's there, LLM missed it → extract again → still bad → human
```

### Chain or agent
In a chain the developer decides the steps; in an agent the model does, using the tools we give it. The model only asks for a tool; our code runs it.
Steps known in advance: chain (cheaper, easier to test). Steps depend on what is found on the way: agent.

### Parallel steps (not in the video, mentioned only)
Steps that don't need each other's output can run together. Saves time, not money. In Ep 06, `parse_job` and `parse_resume` could; `match_resume` waits for both.

### `.parse()` and `.create()` on a cut-off reply (run 2026-12-31, limit of 10 tokens)
`.parse()` raises `LengthFinishReasonError`, so the retry loop works (10 → 40 → 160). `.create()` raises nothing: here the text was empty and `finish_reason` was `"length"`.

## Gotchas and mistakes
- `!x` is C#. Python: `not x`.
- `is not 8` compares objects. Values: `!= 8`. Keep `is` for `None`.
- A `raise` after `return` in the same block never runs; after a retry loop it belongs at the indent of `for`.
- Typed reply: `.message.parsed`. Plain reply: `.message.content`.

## Where this is in my work
Library Signals `pipeline/orchestrator.py`: research → analyst → critique → presentation. The critique is an LLM gate: it scores the
report and can send it back to the analyst, by default at most 2 times. The steps are called agents, but their order is fixed in Python, so overall it is a chain.
