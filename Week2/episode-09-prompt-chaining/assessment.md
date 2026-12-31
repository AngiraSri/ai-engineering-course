# Episode 09 (plan session 9): Assessment

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Date** | 2026-12-30 (ideas 1-3) and 2026-12-31 |
| **Notes** | [notes.md](notes.md) |

Answers are the learner's own, given in chat, shortened here without changing meaning.

## During the lesson

- Wrong score of 30 from a three-call chain, what to check first: `match_resume`, because it produces the score; check its input, and if
  that is wrong go back one call. → Right, with the reason.
- Why one big prompt is harder: the LLM has to do all three jobs in one go. → Half right: that is why the model does worse. Missing: no
  step outputs to look at, so the bug is harder to find.
- One prompt or a chain: message category = one prompt; contract, risk scores and email = chain; polite translation = one prompt.
  → All three right, with reasons.
- Step 1 (find risky clauses) returns an empty list. Which gate: an LLM gate, because this is about quality, not a fact. → Half right:
  "is the list empty?" is a fact, so Python catches it; "were clauses missed?" is judgement, so an LLM check fits there.
- What next: retry once more, then stop; said they were not sure. → Right direction. Missing: the two meanings of an empty list (no risky
  clauses, or the step missed them).

## 31 Dec: recall (2.5/3)

1. Chain, and why it is easier to debug: check the last step's input, go back one step at a time. → Right.
2. When not to use one: when there is a single output. → Half right: the number of different jobs decides, not the number of outputs.
3. Order number is a fact, so Python; polite is quality, so LLM. → Right, the weak answer of 30 Dec is fixed. Retry, then a human.
   One cause of a missing number named clearly, the other only hinted at.

## Warm-up 4: retry loop from the goal only, no plan

Two rounds of 5 minutes; does not run. Right: imports after one hint, client, `for` line, `except` body. Wrong at the end: `.create()` instead
of the typed `.parse()`, `.message.response`, `raise` inside the loop after `return`, `RunTimeError`. Repeat next session.

## Chain or agent

Asked what the idea was meant to teach before answering; it was explained again from the start. Nightly call summaries: chain, the steps are
fixed. → Right. Summary in own words: right. Added: gathering and saving are plain code; the model asks for a tool, our code runs it.

## Coding challenge: `code/chain.py`

First version (two empty functions) was too big a step; the learner stopped. Before that, `is_valid` was written unaided:

```python
if(order_number is None or len(order_number) is not 8 or  !order_number.isdigit()):
    return False
else:
    return True
```

Logic fully right, `None` checked first. Two syntax slips: `!` for `not`, `is not 8` for `!= 8`. With those fixed it passes the same checks.
Then the version with 6 blanks: 6/6, first try. Checked with three emails and both retry paths.

## Quiz (4/4)

1. Bad final answer: start at the input of the last step, go back until the input is right. → Right (one slip of the tongue, corrected by the rest).
2. No number in the email: retry only if a retry can fix it; here it can't, so ask the customer. → Right.
3. Chain or agent: steps predefined, chain; not known, agent with tools. → Right.
4. "Split every prompt": no, only a prompt that does several jobs. → Right. Could add the cost: more calls, slower, errors carried forward.

Point first: yes in 3 and 4; in 2 the point came halfway through.

## Reflection

In the [journal](../../LEARNING_JOURNAL.md). **Confidence (1–5):** 3
