# Learning Journal

My personal record of this course — written in my own words, not a technical reference.

- For **what an episode covered**, see that episode's `notes.md`.
- For **what I want to review**, see the revisit list below.
- This file is chronological. Newest entries go at the bottom, so it reads as a story from episode 1 onward.

---

## Revisit list

Rolling list of things I flagged as shaky. Struck through once genuinely revisited.
Kept here rather than scattered across entries — otherwise these get written down and never acted on.

*From Ep 01 — flagged by the assessment rather than self-identified:*

- [x] ~~**Importing a Python file executes it** — the `if __name__ == "__main__":` guard.~~ *(Ep 01 Q3 → 28 Dec: used in the mini project and explained back correctly.)*
- [x] ~~**`pyproject.toml` vs `uv.lock`** — manifest vs lockfile.~~ *(Ep 01 Q2 → resolved in Ep 02: `uv add openai python-dotenv` installed **18** packages for the 2 requested. `pyproject.toml` records the 2 as a range; `uv.lock` pins all 18 exactly. Demonstrated, not just explained.)*
- [ ] **Truthiness** — `if not x` fires for `None`, `""`, `0`, `[]`, `{}`. Fine for the API-key check; a bug waiting to happen for anything numeric. *(Ep 02)*
- [ ] **Finishing a fix, not just spotting the bug.** Ep 02: found 5/5 bugs, then shipped a fix containing 3 new ones — including omitting the very validation just identified as missing. *(The Ep 01 "errors of omission" pattern, moved from spotting to finishing.)*
- [ ] **Hosted vs local model trade-offs** — cost per call, data privacy, network dependency, version drift. *(Ep 01 Q4 — will matter directly at the Week 8 deployment lectures.)*
- [ ] **Habit, not content: answer every part of a multi-part question.** Three misses in Ep 01 were completeness, not comprehension. *(Applies to code review generally — errors of omission are harder to spot than errors of commission.)* **Ep 03: again** (temperature Q3, "what would you change" unanswered). Three episodes running. Count the question marks before answering. **30 Dec:** missed the "why" once, then answered every part for the rest of the session.
- [ ] **Write the core LLM call from memory.** Ep 03: `ask()` was copied; from memory it had a name typo, a wrong indent and a made-up model name. Redo at the start of the next session, error-free. *(Ep 03)* **Ep 04:** structure right, first try; still needed hints for the fields. Blank page next session. **28 Dec:** whole structure right from a blank page; wrong import order, `load_dotenv()` not called, `usage` in the wrong place. Runs after hints. Repeat in the warm-up.
- [ ] **Which object holds what** in the response (`message.content`, `finish_reason`, `usage`). Practise by writing it, not by memorising. *(Ep 04)* **24 Dec:** hints needed in the warm-up, no hints an hour later. **28 Dec:** `content` and `finish_reason` right, `usage` wrong: it is on `response`, not in `choices`.
- [ ] **Joining Ep 01–05 into one picture, and remembering it.** Learner's worry on 24 Dec. Start each session with a 2-minute recall that includes one older episode; do the Week 1 review. *(Ep 05)* **28 Dec:** review done, 4 of 7 fully right and 3 mostly.
- [x] ~~**Imports:** `from package import thing`.~~ *(28 Dec → 30 Dec: all right from memory, twice.)*
- [ ] **Retry loop with `try / except`** from memory; done with 5 blanks on 28 Dec. *(Ep 06)* **30 Dec:** imports and 6 blanks in 5 minutes, one slip (`.content` instead of `.parsed`). Next: fewer hints. **30 Dec, second time:** no blanks, only the plan in words; structure and imports right, about 6 slips, runs after hints.
- [ ] **Retry loop, 31 Dec:** goal only, no plan: two rounds, not running. `.create()` instead of `.parse()`, `raise` in the wrong place. Next: go back to a plan in words. *(Ep 09)* **31 Dec, second time (warm-up 5):** from a plan in words, the retry logic was right; 3 slips (two messages in one `{ }`, the model name, returned `response`), fixed after one round of hints. Next: a shorter plan.
- [ ] **The streaming loop from memory:** `for chunk in stream`, `chunk.choices[0].delta.content`. 1 of 4 blanks at first, right after hints. *(Ep 10)*
- [ ] **Python words for C# symbols:** `not` for `!`, `and` / `or`, `!=` for values, `is` only for `None`. *(Ep 09)*
- [ ] **`.parse()` is not the Responses API.** `.parse()` raises an error on a cut-off; the Responses API returns `status: "incomplete"`. Mixed up in the mock interview. *(30 Dec)*
- [ ] **Say the term:** context window, regression test set, backoff. Knew the first two ideas, didn't name the second. *(30 Dec)*
- [ ] **Building the chat history:** add question and reply (`role: "assistant"`) after each call. Can explain it; hasn't written it. Practise before agents. *(Session 8)*
- [ ] **Joining lists:** comma = one item in, `+` = join two lists; every item in `messages` is an object. *(Session 8)*
- [ ] **Type against value.** `categories: list[str]` is the type; `Ticket(categories=["billing"])` makes an object with the value. *(Ep 07)*
- [ ] **Saying it in one line.** Knows the concept, wants the short version ready. Ask for one-line answers in every recall. *(28 Dec)* **30 Dec:** point first in nearly every answer after the mock.
- [ ] **Use the parameter, not the global.** `PROMPT` in Ep 04, `COMMENT` on 24 Dec. No error, just wrong once the two differ.
- [ ] **JSON vs Python object.** JSON is text to send or print; the object is what the code works with. *(Ep 06, learner's question)* **28 Dec:** half right; the LLM sends JSON, Pydantic makes the object.
- [ ] **Numbers as numbers.** Total years was `int`, then `str`; it needs `float`. *(Ep 06)*
- [ ] **Python indentation is the block.** A 2-space `return` under 4-space lines is an `IndentationError`. *(Ep 03)*

---

## Entries

### Episode 01 — Course Intro + Tech Stack Setup
**Date:** 2026-08-02 · **Confidence:** 4 · **Assessment:** [Tier 0](Week1/episode-01-intro-setup/assessment.md)

**Most useful thing I learned:**
> Setting up python project and playing around with it.

**Hardest to grasp / still shaky on:**
> All good for now

**Mistakes I made or things that surprised me:**
> Not writing assessment answer fully

**Most alien Python concept coming from C#:**
> No braces

**Tutor note on this entry:**
The self-assessment says "all good," but the concept check found gaps in four of five questions — most notably that importing a Python file *executes* it, which hadn't been encountered at all. The gaps were **completeness, not comprehension**: three questions had two halves and only one half was answered each time. The "mistakes" answer above identifies exactly this, which is the most useful line in the entry.

Confidence recorded as the stated **4**, with a documented split: **4 on the mechanical material** (could rebuild the project setup unaided) and **3 on the conceptual material**. The four items on the revisit list came from this assessment rather than from self-identification — worth noticing, since it's the reason the assessment step exists.

---

### Episode 02 — Understand Your First LLM Call
**Date:** 2026-09-14 · **Confidence:** 4 · **Assessment:** [Tier 2](Week1/episode-02-first-llm-call/assessment.md)

**Most useful thing I learned:**
> LLM API response is stateless. We just send instructions. But the whole conversation is controlled by application. How much context or memory LLM server in next message will receive is decided by application.

**Hardest to grasp / still shaky on:**
> More new concepts

**Mistakes I made:**
_(left blank — see note)_

**Most alien Python concept coming from C#:**
> Python is dynamically typed and C# is strongly typed.

**Tutor note on this entry:**
Clear step up from Episode 01. Concept check was genuinely strong — the closing line of Q6 (*"the model generates the response; your application manages the conversation memory"*) is a real engineering insight and the foundation of the Week 4–5 agent material. Coding challenge written with no hints, plus an unprompted improvement: dropping the explicit `api_key=` after noticing the SDK reads the env var itself. Debugging challenge scored 5/5 on identification **including the error of omission** that was the outstanding Ep 01 weakness — that item is now closed.

Confidence **4 accepted**, unlike Ep 01 where the same rating was challenged. The evidence supports it here.

Two things this entry doesn't record, both worth having:
1. **"Mistakes I made" is blank**, in the episode whose most instructive moment was a mistake — 5/5 bugs found, then a fix shipped containing 3 new ones, including dropping the validation just identified as missing. The second pass was clean. *Finding a bug and fixing it are different skills* is the durable lesson here.
2. **The model returned a confidently wrong answer** and it went unremarked. Asked Kohli's age with correct context, it recalled his birthdate right, computed against its own frozen "now," and said *"34 years old as of now"* — wrong by three years, no hedge, from the same model that had volunteered its cutoff an hour earlier. That single line is the most valuable artefact of the episode and the concrete motivation for everything in Week 3.

**Note on the gap:** roughly six weeks passed between starting and finishing this episode. Worth a quick re-read of `notes.md` before Episode 03, since the Ep 01→02 momentum has cooled.

---

### Episode 03 — System Role + Temperature
**Date:** 2026-12-21 (plan session 1, routine day 1) · **Confidence:** 3–4 · **Assessment:** [Tier 1](Week1/episode-03-system-role-temperature/assessment.md)

**Most useful thing I learned:**
> The system prompt beats the user prompt. Not every time, but mostly. If it really matters, we have to put a check in the code.

**Hardest to grasp / still shaky on:**
> Writing the code. I'm still not sure how to connect all the dots and write it on my own. Maybe it will come as we keep writing it.

**Mistakes I made:**
> I forgot that the messages API is stateless by default and doesn't remember anything on its own. The conversation history has to be sent from the application side each time.

**Tutor note on this entry:**
The best moment was the learner's own: the test deliberately put the system rule ("no more than 3 bullets") against the user's request ("5 reasons"), and the system won 9/9 at every temperature. The tutor first misread the result from an unsaved file and was corrected. The honest moment mattered as much: the learner said unprompted that `ask()` and the loop were copied, and asked why write code at all when AI writes it at work. Answer: interviews ask for live Python with no help, and you can't judge code you couldn't write. That became the new Step 5 rule (core from memory, boilerplate free). From memory the structure was right, with three errors Python would have stopped at. Stateless was wrong in the first quiz and right three times after, so it's recorded as fixed in the session, not yet over time. The multi-part miss from Ep 01 showed up again.

---

### Episode 04 — Tokens explained
**Date:** 2026-12-22 and 2026-12-23 (plan session 2) · **Confidence:** 3–3.5 · **Assessment:** [Tier 1](Week1/episode-04-tokens/assessment.md)

**Most useful thing I learned:**
> The segregation between input and output tokens, and what exactly a token is: a number mapped to a chunk of text. Input is a combination of your system message, your user input, your chat history and a small chat wrapper.

**Hardest to grasp / still shaky on:**
> Remembering which object is present under which. Why do I have to remember this? For the Anthropic API the object would be different.

**Mistakes I made:**
> If you give me a plain thing, writing the code would be difficult for me. But at least I'm clear with the other things.

**Tutor note on this entry:**
All six TODOs were the learner's own work, a real step up from Ep 03, where `ask()` was copied. Finding the right field took several tries. The wrong guess (7 tokens, really 24) taught the most: everything sent is counted. The question about memorising is a good one: remember the ideas, look up the names, and only the core call has to come from memory. The learner also asked for live watching during coding tasks, which worked.

---

---

### Plan session 3 — Choosing a model
**Date:** 2026-12-24 · **Confidence:** 3.5 · **Assessment:** [Tier 1](Week1/session-03-choosing-a-model/assessment.md)

**Most useful thing I learned:**
> Similar to how the input token is a combination of system prompt, input message, chat history and some metadata, the output token is a combination of the output, the hidden reasoning tokens if the model has reasoning, and some metadata. Second, how we choose the model: three parameters, quality, cost and speed. Start with the lower model, focus on the quality, keep improving the prompt, so that you have the balance of all three.

**Hardest to grasp / still shaky on:**
> Writing the code. I don't remember where exactly the things are, under which object it is present.

**Tutor note on this entry:**
3.5 is fair: concepts about 4, writing the code about 3. The shaky point is real but moving: hints needed for the field
names in the warm-up, none in `compare_models.py` later the same day. The input/output token comparison is the learner's own.

---

### Episode 05 — Pydantic + JSON
**Date:** 2026-12-24 (second session of the day) · **Confidence:** 3–3.5 · **Assessment:** [Tier 1](Week1/episode-05-pydantic-json/assessment.md)

**Most useful thing I learned:**
> For the code it is difficult to deal with string format, that is why we must deal in JSON format. Pydantic helps us in doing this. It acts like a gatekeeper and checks the response from the LLM. It doesn't check if the content is correct, but it checks the format and any rules we describe. We have two ways: json_object, where we tell the schema in the prompt and have to validate it, and parse, where the API enforces the schema and we get the object of our class itself.

**Hardest to grasp / still shaky on:**
> Writing the code. And combining the whole concept from first to five: I don't know till what time I'll remember. We are slowly building the blocks, but how much I would remember, that is shaky to me.

**Tutor note on this entry:**
Fair rating. The learner went from "a library to read and write JSON" to "a gatekeeper that checks the format, not the
content" in one session. The worry about forgetting is about time, not understanding: today's Ep 04 fields came back within
an hour of practice. Answer: short recalls of older episodes at the start of each session, and the Week 1 review.

---

### Episode 06 — First AI mini project (first half)
**Date:** 2026-12-25 to 2026-12-27 · **Confidence:** 3 · **Assessment:** [Tier 1](Week1/episode-06-mini-project/assessment.md)

**Most useful thing I learned:**
> The model is sending us the JSON. We send the form with the help of the class, the model fills up that form and sends the JSON. And because we are using Pydantic and parsed, we get the Python object.

**Hardest to grasp / still shaky on:**
> Nothing as such. I'm learning right now, and maybe it's just that the confidence is not there.

**Tutor note on this entry:**
A 3 is honest, and the work was a little better than that. The first parser needed help with errors. The second, with a
nested class and optional fields, was already working when it came for review. The learner asked how to read an error rather than for the fix, which
is the habit that builds the confidence.

---

### Episode 06 — First AI mini project (second half) and Week 1 review
**Date:** 2026-12-28 · **Confidence:** 3 (mini project), 3 (whole Week 1 picture) · **Assessment:** [Tier 1](Week1/episode-06-mini-project/assessment.md) · [Week 1 review](Week1/week-1-review.md)

**Most useful thing I learned:**
> This was more of the revision point of view. It's like connecting the dots, how exactly the call should happen, which are the fields which we look for.

**Hardest to grasp / still shaky on:**
> The concepts I'm okay. The one-liners, maybe I'm still shaky, but I know the overall concept, I'll be able to explain. And then obviously the code: from package import the class, package in smaller case, class in upper case. Where exactly these objects are present. I know I remember it, I have coded it, but I keep forgetting it.

**Tutor note on this entry:**
3 and 3 are fair: concepts nearer 4, code nearer 2.5. The learner asked whether to stop writing code, then saw that concepts
alone won't pass an interview. Agreed: a short list of patterns from memory, a 5-minute warm-up each session, and the rest
written by the tutor. "The system message is an ask, it doesn't enforce anything" is the learner's own line.

---

### Episode 07 — Prompt engineering
**Date:** 2026-12-29 and 2026-12-30 · **Confidence:** 3 · **Assessment:** [Tier 1](Week2/episode-07-prompt-engineering/assessment.md)

**Most useful thing I learned:**
> A prompt is an ask, not the enforcement. The six points that should be in the prompt: role, task, constraint, output format, example, fallback; then test the hard cases, update the rule and retest. Prompt injection is a line fed to the model so that it does something which is not expected; to stop this, we should enforce the rule in the code. Literal promises the valid answer, not the correct one.

**Hardest to grasp / still shaky on:**
> Not answered in the reflection. Said during the session, about `Ticket(categories=[...])`: "I think my Python concepts are very weak."

**Tutor note on this entry:**
A 3 is fair as an average: concepts nearer 4, Python nearer 2.5. The refund limit went into the prompt in the morning and into
code by the quiz. When the nested type didn't make sense, the learner stopped and asked for the step below it, then wrote the
line unaided and predicted the result.

---

### Mock interview 1 — Ep 01 to 07, concepts only
**Date:** 2026-12-30, by voice, 8 questions and 2 follow-ups · **Tutor's rating:** concepts 3.5, clarity 3

Taken from the automatic voice record, so some words may be misheard.

| Question | Result | Missing |
|---|---|---|
| What is a token, why does it matter | Half right | Limits: context window and the output cap. Said "mainly for the billing only" |
| Why structured output | Right | `.parse()` makes the API enforce the schema |
| Cut-off or failed call | Mostly right | Mixed `.parse()` with the Responses API; waiting between retries for rate limits |
| System against user message | Right | The split is not a security wall |
| How a chatbot remembers; long chats | Right, best answer | Trimming old messages |
| Secret code in the system prompt | Right | |
| Is the new prompt really better | Mostly right | A fixed test set, several runs each; the term regression test |
| Only three tags allowed | Right | `Literal` works with `.parse()` |

**Not asked:** temperature, choosing a model, invented facts and knowledge cutoff, optional fields. For the next one.
**Fix first:** the one-line answer before the explanation; the exact term.

---

### Plan session 8 — Prompt caching
**Date:** 2026-12-30 (second session of the day) · **Confidence:** 3–3.5 · **Assessment:** [Tier 1](Week2/session-08-prompt-caching/assessment.md)

**Most useful thing I learned** (shortened):
> The whole picture of how the conversation with the LLM works. The roles act as markers, the tokenizer converts the text into numbers, the model reads them and produces the response in numbers, and it's converted back to text. Caching makes the response faster and cheaper, but the context window doesn't get shorter; for that we summarise or trim old messages. Cache is not a memory: the memory is stored somewhere else and gets sent with the next message.

**Hardest to grasp / still shaky on:**
> The coding. Keeping all this in my mind. I think we are progressing, but it still feels shaky that I have to keep revising all the points I've understood.

**Tutor note on this entry:**
Fair rating. The learner stopped the lesson five times to ask, and each question fixed something real: who does the caching, why it
is cheaper, how `+` joins lists, how the chain of messages is built, where a chat is stored. The one-go recap was correct. One
wording fix: `+` joined **lists** today, not strings. "Point first" is visibly better than in the mock interview the same day.

---

### Episode 09 — Prompt chaining
**Date:** 2026-12-30 and 2026-12-31 · **Confidence:** 3 · **Assessment:** [Tier 1](Week2/episode-09-prompt-chaining/assessment.md)

**Most useful thing I learned** (shortened):
> What exactly prompt chaining is, and when to go for it and when not: one job, a single prompt is enough; multiple jobs, prompt chaining. And I'm getting the concept of what an agent means: something that can do my task with the multiple required LLM calls.

**Hardest to grasp / still shaky on:**
> Writing the code. Phrasing the answers properly.

**Tutor note on this entry:**
A 3 is fair: concepts nearer 4 (quiz 4/4), code nearer 2.5. The agent definition given here also fits a chain; what makes it an agent is that
the model decides the next step, which the learner said correctly in the quiz. The `is_valid` logic came from a blank page and was right.

---

### Episode 10 — Streaming
**Date:** 2026-12-31 (second session of the day) · **Confidence:** 3 · **Assessment:** [Tier 1](Week2/episode-10-streaming/assessment.md)

**Most useful thing I learned** (shortened):
> How streaming works. Instead of getting the whole response and then showing it, the one-liner is: loop in the stream, open the chunk, send the text to the browser or print it, save the text. Streaming only reduces time to first token. It does not reduce the cost or the total time.

**Hardest to grasp / still shaky on:**
> Writing the code.

**On how I'm taught:**
> The picturization is very good, it came into my mind. I want it like this in every episode. In prompt chaining there's no picture in my mind. Teach first, then I go through the video at 2x speed as a revision.

**Tutor note on this entry:**
A 3 is fair: concepts nearer 4 (quiz 4/4), code nearer 2.5. The learner said "I'm not getting this" twice, about where `stream` lives and how
the pieces reach the browser, and both became clear with a picture. The one-line picture is the learner's own. Ep 09 now has one too.
