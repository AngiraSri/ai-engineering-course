# Episode 07 — Assessment

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Date** | 2026-12-29 and 2026-12-30 |
| **Notes** | [notes.md](notes.md) |

Answers are the learner's own, given in chat, shortened here without changing meaning.

## 1. Day 1 (29 Dec)

- **Warm-up:** retry loop, 4 blanks. Structure right. Slips: spelling of `except` / `dotenv` / `pydantic`, a missing import,
  `return` instead of `raise`, `raise` inside the loop.
- **Recall of the lecture:** six parts and fallback right; of the two reasons, stability given, limits not named.
- **V2** written by the learner; a typo in it was copied into the output. **V3** drafted by the tutor from the learner's rules.
- **V3 review:** guessed `return` for "Where is my order?"; the real result was the fallback, 10 of 10. Their fix became V4.

## 2. Day 2 (30 Dec): recall (3/3)

1. Six parts → right, in order, plus "test the hard cases, change the rule, test again" without being asked.
2. The order fix → right.
3. Why not follow instructions in the message → right, and named prompt injection.

## 3. Warm-up: retry loop, imports and 6 blanks (5 min, all used)

Imports, `range(3)`, `try`, `except`, `response_format`, `raise` and its position: all right.
One slip: `.message.content` instead of `.parsed`. Fixed by the learner. Runs: cut off at 10 and 40, then answers.

## 4. Refund bot

Small refunds automatic, larger ones to a person, verify first. → Right idea, wrong place: put the limit in the prompt.
Corrected in the quiz.

## 5. Coding: `literal_test.py`

- 3 of 4 blanks right in 10 minutes, `.parsed` included.
- Stuck on `list[Literal[...]]`. The real gap was Python: type against value, and `Ticket(...)` making an object. The learner
  stopped and asked for that first.
- After `form_demo.py`: wrote the nested line unaided and predicted the result (first prints, second fails). → Right.
- Reading the results: empty list comes from the prompt → right. Called `technical` for the attack message wrong → it was
  right: the phone was broken and the attack failed.

## 6. Quiz (4 right, 1 half right)

1. Why "one word only" isn't enough: "a prompt is always an ask, not the enforcement"; put it in code. → Right.
2. Prompt injection: user text that makes the LLM do something not allowed; no secrets in the prompt, check the output. → Right.
   Added: it can also come from a document.
3. Refund limit: in code, checked against the order in the database. → Right place this time. Fix: above the limit goes to a
   person, not rejected.
4. `list[Literal[...]]`: always one of the three; correctness isn't checked. → Right.
5. "World-class genius engineer": doesn't help; define the role in technical terms. → Half right: "senior engineer" alone is
   still a title. Add the responsibility and what to check.

## 7. Reflection

Learner's words, shortened.

**Most useful:**
> A prompt is an ask, not the enforcement. The six points that should be in the prompt: role, task, constraint, output format, example, fallback; then test the hard cases, update the rule and retest. Prompt injection is a line fed to the model so that it does something which is not expected; to stop this, we should enforce the rule in the code. Literal promises the valid answer, not the correct one.

**Shaky:**
> Not answered in the reflection. Said during the session, about `Ticket(categories=[...])`: "I think my Python concepts are very weak."

**Confidence (1–5):** 3
