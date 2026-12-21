# Episode 03 — System Role + Temperature

| | |
|---|---|
| **Week** | 1 |
| **Date completed** | 2026-12-21 (plan session s01) |
| **Source notes** | [source-notes.md](source-notes.md): Claude's notes from the full lecture transcript ([video](https://www.youtube.com/watch?v=aF0IK2sIQyY)) |
| **Code** | [code/](code/) |
| **Confidence** | 3–4/5 (own rating) |

---

## What this episode covered

The three message roles (system, user, assistant) and temperature: who sets the standing rules, and how much the
answer varies from run to run.

---

## Concepts

### Message roles

**What it is:** every call sends a list of messages. `system` = the developer's standing rules for the whole
conversation, weighed above the user's turn. `user` = the person's input. `assistant` = the model's earlier replies,
sent back by the app as history.

**C#/.NET analogy:** system message ≈ configuration injected at startup (`IOptions<T>`); user message ≈ the request body.

**Picture / analogy:** the kitchen's house rules on the wall (system), the customer's order (user), the dishes already
served (assistant). The chef reads the wall rules before every order.

**Why it matters:** the model is stateless (Ep 02). The app rebuilds the list on every call. Forget the system message
on call 2 and the rule is gone for that call. A system rule is a strong priority, not a lock: prompt injection can get
round it, so rules that really matter are also checked in code.

### Temperature

**What it is:** how the model picks the next word from its ranked list of candidates. Low = nearly always the top
choice; high = flatter odds, so unlikely words get picked; near 2 it degrades into nonsense. OpenAI range 0–2.

**C#/.NET analogy:** 0 ≈ `items.MaxBy(x => x.Weight)`; high ≈ a weighted `Random.Next()` with flattened weights.

**Picture / analogy:** a waiter recommending a dish: at 0 always the bestseller, at 0.7 sometimes the special, at 2
the napkins.

**Why it matters:** temperature controls **variety, not truth**. At 0 a wrong answer is wrong every time. 0 is also not
perfectly identical on OpenAI (one word changed in our runs).

---

## Where this is in my work

- **Library Signals** (Claude): `system=` is a **separate top-level parameter** (`llm_router.py:132`); `messages` holds
  only `user` / `assistant` roles (`llm_router.py:133`). No temperature: Claude 5.5 returns 400 for any non-default
  `temperature` / `top_p` / `top_k` (`claude_models.py:9`, `llm_router.py:83`).
- **First Take** (OpenAI): system is a message role; `DefaultTemperature = 0.2`, `SummaryOnlyTemperature = 0.0`
  (`Constants.cs:694, 700`, used in `OpenAIService.cs:190`).

**Idea to propose:** none yet. (If First Take ever moves a call to Claude 5.5: drop the temperature, or it fails with 400.)

---

## Python notes (for a C# developer)

| Python | C# equivalent | Notes |
|---|---|---|
| Indentation defines blocks | `{ }` | A `return` indented 2 spaces under a 4-space block is an `IndentationError` |
| `[{"role": ..., "content": ...}]` | `List<Dictionary<string,string>>` / a record list | The messages list |
| `f"Temperature: {t}"` | `$"Temperature: {t}"` | f-string = interpolated string |
| `for run in range(3):` | `for (int run = 0; run < 3; run++)` | |

---

## What we built

Same prompt at temperatures 0, 0.7 and 1.2, three runs each. The learner designed the test: **system says "don't give
more than 3 bullet points", user asks for 5 reasons**, a deliberate conflict.

```
code/
└── temperature_test.py    # 3 temperatures × 3 runs, same system + user prompt
```

**Result:** 3 bullets in 9 of 9 runs: the system rule beat the user's request at every temperature. Higher temperature
changed the wording much more than the ideas (quality of life / prevention / longevity in almost every run; one new
idea, productivity, at 0.7). At 0, run 3 changed one word.

---

## Commands used

```powershell
# run from the course folder, or uv falls back to system Python and the path is wrong
cd "C:\Users\asrivastava\Personal\Learning\Baisc AI Learning"
uv run python "Week1/episode-03-system-role-temperature/code/temperature_test.py"
```

---

## Gotchas and mistakes

- **Ran from the wrong folder** (`Personal`): file not found, and `uv` used system Python 3.14 instead of the project
  `.venv`. Run `uv` from inside the project folder.
- **`ask()` and the loop were copied, not written.** From memory afterwards: structure right, but a name typo
  (`resposne` / `response` → `NameError`), a 2-space `return` (`IndentationError`) and a made-up model name (`gpt4.4`
  → 404). Led to the new Step 5 rule in `LEARNING_GUIDE.md`.

---

## Verification

- [x] Code runs without errors
- [x] Output matches what was expected (system rule held 9/9)
- [ ] I can explain every line of what was written: the core `ask()` can't yet be written from memory without errors

---

## Deviations from the course

None in the code (OpenAI Chat Completions, `gpt-4o-mini`, as in Ep 02). Source notes replaced by an own-words recall
check, since the lecture notes were handwritten.
