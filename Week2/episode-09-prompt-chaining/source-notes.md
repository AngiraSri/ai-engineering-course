# Ep 09, Prompt Chaining: source notes

Video: https://www.youtube.com/watch?v=-aOdRksvZSo (Padho with Pratyush, about 41 min, Hindi). Notes from the auto-captions, 30 Dec 2026.

| Time | What it says |
|---|---|
| 0:00–3:54 | Replies to comments: ReAct is a concept, not something you code by hand; learn syntax by writing code yourself |
| 3:54–8:53 | What it is: one big prompt vs. small prompts, one job each, each answer feeding the next. Picture: building a house |
| 9:04–13:20 | Resume example in 4 steps: resume skills, job skills, match and score, then an if/else on the score (over 60: HR call, else rejection email) |
| 13:30–18:11 | Why 1: debugging. A good resume scores 30: with one big prompt you can't tell which step failed |
| 18:11–18:55 | Why 2: modularity. Fix one step, leave the rest |
| 18:55–21:06 | Why 3: a different model per step, costly for hard steps, cheap for easy ones |
| 21:06–21:22 | Why 4: retry one step only |
| 21:22–23:43 | Chaining vs. ReAct: in a chain the developer decides the steps; in ReAct the model decides |
| 23:43–32:01 | Live code: `ask_llm()`, then three step functions |
| 32:29–36:46 | Live bug: missing `f` before the string, so the model got the word "resume", not its content. Found by printing each step |
| 37:07–40:14 | Second bug: chatty output from the extract steps upset the match; fixed with "comma separated skills only". Score 60 |

## Currency and accuracy check
- The idea is current. Passing plain comma-separated text is the older way: we pass typed objects with `.parse()` (Ep 05, 06).
- `time.sleep(2)` between calls is a workaround for free-tier limits. Proper way: retry with backoff (plan session 11).
- "ReAct needs no implementation": simplified. A loop still has to run the tools; a library or the provider often does it. See Ep 08 and session 12.
- Not in the video: checks (gates) between steps, the cost of chaining (more calls, slower, errors carried forward), and parallel steps.

## Real examples
- Learner's own Ep 06 app is already a chain: `parse_job` -> `parse_resume` -> experience check in Python -> `match_resume`.
- Library Signals `pipeline/orchestrator.py`: research -> analyst -> critique (can send the report back) -> presentation.
