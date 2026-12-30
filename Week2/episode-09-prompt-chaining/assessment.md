# Episode 09 (plan session 9): Assessment

> ## RESUME HERE (stopped Wed 30 Dec 2026, about 21:10)
> The learner chose to stop: a third session in one day felt like a burden. No code written yet.
>
> **Done:** Idea 1 (what a chain is, debugging it), Idea 2 (gains and costs, one prompt or a chain), Idea 3 (gates).
> **Next, in this order:**
> 1. Two-minute recall: what is a chain, when not to use one, Python gate or LLM gate.
> 2. Re-ask the gate question with a new example (it was the weak answer, see below).
> 3. Chain vs. ReAct: in a chain the developer decides the steps, in an agent the model does. Short: steps that can run in parallel.
> 4. Code, 5-15 lines by the learner: a small chain with a Python gate, reusing the Ep 06 `.parse()` style. Files, data and prompts by the tutor.
> 5. Quiz, reflection, then ask which order worked better (teach first or video first).
>
> Teaching notes and the video parts worth watching: [source-notes.md](source-notes.md).

| | |
|---|---|
| **Tier** | 1 (concept checks + code) |
| **Date** | started 2026-12-30, not finished |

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
