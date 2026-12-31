# Revision sheet: the crux of each episode

**The one file to revise from.** Each episode has two parts:
- **Remember:** 2–4 one-liners, the bare minimum that should stick. Read these for a 2-minute refresh.
- **Interview Q&A:** the question as an interviewer asks it, and a short answer to say out loud. To revise: cover the
  answer, say it, then check.

Added at the end of every session (since 2026-12-21). Detail lives in each episode's `notes.md`; you shouldn't need it
to revise.

---

## Episode 01 — Intro + setup

**Remember**
- AI engineering = building around a hosted model through its API (calls, retrieval, evaluation), not training or
  hosting models yourself.
- One project = one virtual environment (`.venv`); `uv` creates and uses it for you. Run `uv` from the project folder.
- API keys live in `.env`, which is git-ignored before the first commit. A pushed key has to be rotated; deleting it
  later doesn't remove it from history.
- Importing a Python file runs its top-level code; `if __name__ == "__main__":` keeps code from running on import.

**Q: Why use a hosted LLM API instead of running a model locally?**
No GPU or big RAM needed, just a key and internet. Trade-off: you pay per call, send data to a provider and depend
on the network; local models give privacy and control but need hardware and upkeep.

**Q: You accidentally pushed an API key to GitHub. What do you do?**
Rotate (revoke and replace) the key at once. Deleting it in a new commit isn't enough, because it stays in the history.

---

## Episode 02 — First LLM call

**Remember**
- An LLM call = API key + client + model name + list of messages. Everything else is built around it.
- **The API is stateless: the app sends the conversation history every call, and decides how much to send.**
- You pay per token, input and output; output costs more. Long chats cost more because the history is resent.
- Models have a knowledge cutoff and don't know it: they can be confidently wrong.

**Q: Does an LLM remember the earlier messages in a conversation?**
No. The chat API is stateless. The app sends the whole history on every call, and it decides how much history to send,
so the app owns the memory, not the model.

**Q: Why does a long chat get more expensive with every message?**
Because the full history is resent and billed as input tokens on each call, so input grows with every turn. Trimming or
summarising old history is the app's job.

**Q: What are the parts of a basic LLM API call?**
An API key (auth), a client, a model name and a list of messages. Everything else in AI engineering is built around
that one call.

**Q: What is a token, and which side costs more?**
A common chunk of text mapped to a number, often part of a word (roughly 4 characters of English). Input and output are both billed, and output costs several times more per token,
so limiting how much the model writes is the main cost lever.

**Q: What is a knowledge cutoff, and why is it dangerous?**
The date the model's training data stops. The danger is that it doesn't know it's out of date and answers confidently
anyway (it gave a wrong age with no hedge). Fresh or private data has to be given to it: that's what RAG is for.

**Q: Is every LLM API stateless?**
Chat Completions is. OpenAI's Responses API can keep state on the server (`previous_response_id`). Trade-off: app-owned
memory gives control and portability; provider-owned memory is less code but more lock-in.

---

## Episode 03 — System role + temperature

**Remember**
- Roles: **system** = the developer's standing rules, **user** = the person, **assistant** = the model's earlier replies
  (resent by the app).
- The system prompt usually beats the user (my test: 9 of 9), but it's not a lock: check what really matters in code.
- **Temperature = how varied the answers are, not how true.** Low for summaries and facts, higher for ideas. Default
  is 1, not 0.
- OpenAI: system is a message role. Claude: a separate `system=` parameter, and Claude 5.5 rejects custom temperature.

**Q: What are the message roles in a chat API, and who writes each?**
System: the developer's standing rules for the whole conversation. User: the person's input. Assistant: the model's
earlier replies, sent back by the app as history.

**Q: Why does the API take a list of messages and not one string?**
The model is stateless, so the app sends the history each call, and the list carries the roles: which part is the
rule, which is the user, which was the model's own earlier answer.

**Q: If the system prompt and the user disagree, who wins?**
Usually the system prompt: the model weighs it above the user turn. In my test, system said "max 3 bullets", user
asked for 5, and the system won 9 of 9 runs. But it's not a security boundary (prompt injection), so anything that
really matters is also checked in code.

**Q: The app forgets to send the system message on the second call. What happens?**
The rule is gone for that call. The model only knows what's in the current request.

**Q: How do OpenAI and Claude differ in where the system prompt goes?**
OpenAI: a message with `role: "system"` inside the messages list. Claude: a separate top-level `system=` parameter;
`messages` holds only `user` and `assistant`.

**Q: Why does a system role matter in a real product, beyond toy examples?**
It lets one model play different jobs. You can run several agents with different system prompts (architect,
developer, tester), and each answers from its own role. Without it every agent is the same generic assistant.

**Q: Is an LLM a source of truth?**
No, it's a prediction machine: it predicts the most likely next words from training, unlike a search engine that
looks facts up. That's why it can be confidently wrong, and why facts have to be given to it (RAG) or checked.

**Q: What does temperature do?**
It controls how the next word is picked: low means nearly always the most likely word, so answers repeat; high
flattens the odds, so answers vary more (and near 2 turn into nonsense). OpenAI's range is 0–2.

**Q: Does temperature 0 make the answer correct or fully deterministic?**
Neither. It makes it consistent, not true: a wrong answer comes out wrong every time. And OpenAI isn't perfectly
identical even at 0.

**Q: If you don't pass a temperature, what do you get?**
The provider's default, which for OpenAI is 1, not 0. If you want low randomness, set it explicitly. (The Ep 03
lecture gets this wrong.)

**Q: What temperature would you use for a summary, and for brainstorming?**
Summary, extraction or a medical/legal assistant: 0 to 0.2, for consistency. Brainstorming or subject lines: about 0.8 to 1.0, for variety.
Higher temperature changes the wording much more than the ideas.

**Q: Your code sets `temperature=0` and you move it to a newer reasoning model. What happens?**
It may fail: Claude 5.5 returns a 400 for any non-default temperature, top_p or top_k. Remove the parameter, and get
consistency from tighter instructions and a fixed output format instead.

---

## Episode 04 — Tokens

**Remember**
- A token is a common chunk of text mapped to a number. The tokenizer converts both ways; the model only sees numbers.
- **Input = system message + history + question + a small chat wrapper**, so `prompt_tokens` is more than my text (24, not 7).
- `max_tokens` caps the **output only**, and you pay for what is produced, not for the cap.
- `finish_reason`: **`stop` = finished, `length` = cut off.** Check it before you save or cache a reply.

**Q: Why tokens and not words or letters?**
Letters make the input far too long; a word list never ends (names, typos, brands). Tokens are the middle way: common
words stay whole, rare ones split into known pieces.

**Q: My prompt is 7 tokens but the API reports 24. Why?**
It counts everything sent: the system message, any history and the chat format's markers, not only my text. I trust
`response.usage` for the real cost.

**Q: What does `max_tokens` limit, and does it make the answer shorter?**
Only the output. It cuts the answer off; it doesn't tell the model to be brief. For a short answer, ask for one in the
prompt and keep the cap as a safety net.

**Q: How do you know a reply was cut off?**
Check `finish_reason`: `length` means it hit the cap, `stop` means it finished. In Claude it is `stop_reason`:
`max_tokens` or `end_turn`.

**Q: A 1,000-token system message and 200 calls: what does it cost?**
200,000 input tokens before any question is counted, because the API is stateless and the system message goes every time.

**Q: Cap 500, the model wrote 201 tokens. What are you billed?**
201 output tokens plus the input. The cap is a limit, not a charge.

**Q: Do you know the response fields of every provider by heart?**
No. I know what to look for (text, why it stopped, tokens in and out) and check the names in the docs.

---

## Plan session 3 — Choosing a model

**Remember**
- **Pick the cheapest model that is good enough:** start small, test on real examples, fix the prompt, then move up.
- **Compare cost per call, not price per token.** Luna is cheaper per token but cost about 4 times more on my test.
- Reasoning models think in hidden tokens: billed as output, and counted inside the cap.
- Models get retired: keep the name in one place, and test again after changing it.

**Q: How do you choose a model for a feature?**
Quality first, then speed and cost. I test a small model on real examples, improve the prompt, and move up only if it
still isn't good enough. I compare the cost per call, not per token, and keep the name in config because models retire.

**Q: Model A is cheaper per token than model B. Is it cheaper to run?**
Not always. A reasoning model bills its hidden thinking as output. In my test the cheaper-per-token model used 34 output
tokens against 1, and the call cost about 4 times more.

**Q: The reply is empty and `finish_reason` is `length`. What happened?**
It's a reasoning model and the cap was too small: the thinking used all the tokens before any answer was written. Raise
the cap or lower the reasoning effort.

**Q: When is a small model the right choice?**
Short, fixed-format, high-volume work like classification or relevance checks, where speed and cost matter most.

**Q: Your model is being retired. What do you do?**
Change the name in one place, then run the same test examples on the new model. Check the parameters too: `gpt-6-luna`
rejects `max_tokens` and `temperature=0`, which the old model accepted.

---

## Episode 05 — Pydantic + JSON

**Remember**
- Code reads the reply, not a person, so ask for JSON with named fields, not text.
- **Pydantic is the guard: it checks fields, types and allowed values. It checks the shape, not the truth.**
- `json_object` = valid JSON, schema only requested. `.parse()` = the API enforces my schema.
- A reply that fails: retry once or twice, then log it and leave it out. Never save bad data.

**Q: How do you get reliable data out of an LLM?**
Define the shape as a Pydantic class and let the API enforce it with structured output. Say in the prompt what each field
means. Validate the reply, retry if it fails, then log it and leave it out. Check the content separately on real examples.

**Q: What does Pydantic add over `json.loads`?**
`json.loads` only tells me it's valid JSON. Pydantic checks fields, types and allowed values, gives me a typed object, and
raises a clear error if something is wrong.

**Q: `json_object` or a schema-enforced call?**
Schema-enforced (`.parse()` in the OpenAI SDK). `json_object` promises valid JSON but not my fields.

**Q: With an enforced schema, what can still go wrong?**
The reply can be cut off by the token cap, the model can refuse, or the values can be untrue: a right shape isn't a right answer.

**Q: The model adds a field you didn't ask for. Does Pydantic fail?**
No, extras are ignored by default. Set `extra="forbid"` if they should fail.

---

## Episode 06 — First AI mini project (first half)

**Remember**
- **Prompt + text + class go in; a typed object comes out.** The model sends JSON; Pydantic turns it into the object.
- The prompt asks, the class enforces. They must say the same thing.
- Optional (`str | None = None`) when the text may not have it, so the model can say "not found" instead of inventing.
- If I'll do maths or compare sizes with it, make it a number, not text.

**Q: How do you match a resume to a job description with an LLM?**
Turn both texts into typed objects first, then compare field by field: skills with skills, years with years. Comparing
raw text with raw text is hard to check and hard to explain.

**Q: Why make a field optional in an LLM output class?**
So the model can say "not found" instead of making up a value. In my test a required `int` came back as `0` every time
the text didn't mention it; the optional one came back as `None`.

**Q: How do you extract repeating data, like jobs in a resume?**
One class for a single item, and a list of that class in the parent: `experiences: list[Experience]`.

**Q: What is the difference between JSON and a Python object?**
JSON is text for sending and storing. A Python object lives in my program's memory, with fields I can use directly.
Pydantic converts both ways.

**Q: How do you read a Python traceback?**
Bottom line for what went wrong, the lowest line from my own file for where, then trace the bad value back to where it was made.

---

## Episode 06 — First AI mini project (second half)

**Remember**
- **Exact rules go in code; judgement goes to the LLM.**
- The system message is an ask. It doesn't enforce anything.
- Cut-off reply: raise the limit, retry, then fail with a clear error. Never retry a refusal.
- **From** the box, **import** the tool: `from openai import OpenAI`. Package small, class in capitals.

**Q: Why ask an LLM for reasons along with a score?**
The score is the model's judgement, not a measurement, and it can change between runs. Reasons let a person check it.

**Q: Why check the years of experience in code and not with the LLM?**
It has one exact answer. Code gets it right every time, I can test it, and it saves a call.

**Q: What do you do when an LLM reply is cut off?**
Detect it, never save it, retry with a higher limit, then fail with a clear error. With `.create()` I check `finish_reason`;
with `.parse()` the SDK raises an error and I catch it.

**Q: Why not retry a refusal with a bigger token limit?**
More room doesn't change the model's decision, and I'd pay again.

**Q: What does `if __name__ == "__main__":` do?**
Importing a file runs its top-level code. This keeps some code for when the file is run directly, so others can import its
functions safely.

**Q: Why send every LLM call through one function?**
The model name, limits, retries and errors are handled once, so a change is made in one place.

---

## Episode 07 — Prompt engineering

**Remember**
- **A prompt is an ask, not an enforcement.** What must hold goes in code.
- **Six parts: RTCOEF.** Role, task, constraints, output format, examples, fallback. Then test the hard cases.
- **Prompt injection:** text from a user or a document that changes what the model does. A prompt line is not a lock.
- **Literal promises a valid answer, not a correct one.**

**Q: How do you write a good prompt?**
Six parts: role, task, constraints, output format, examples and fallback. Then I run hard cases several times, find the unclear rule, fix it and test everything again.

**Q: The prompt says 'reply with one word only'. Is that enough for code?**
No. A prompt is an ask, not an enforcement. I use Literal in the output class, so the API only allows the values my code expects.

**Q: What is prompt injection, and how do you defend against it?**
Text from a user or a document that changes what the model does. A prompt line lowers the risk but isn't a lock: no secrets in the prompt, limited access, output checked in code, and a person for risky actions.

**Q: A bot can issue refunds. Where does the limit go?**
In code. The model only asks for the refund; code checks the order in the database, caps the amount and the total, and sends larger ones to a person.

**Q: What does Literal guarantee, and what doesn't it?**
The value is always one of my allowed ones. It can still be the wrong one, so I test correctness on hard examples.

**Q: Does 'You are a world-class genius engineer' improve a prompt?**
Praise doesn't add information. I name the job, its responsibility and what to check, such as: review this code for bugs and security, and give the line for each problem.

---

## Session 8 — Prompt caching

**Remember**
- **Stable first, changing last.** One early change and everything after it is read again.
- **Same tokens, lower price.** Cached input costs about a tenth; the context window is just as full.
- **The cache saves money, not memory.** The app's history is the memory.
- **Comma = one item in. `+` = join two lists.**

**Q: What is prompt caching?**
The provider keeps the already-processed start of a prompt, so repeated calls are cheaper and faster. The answer is still generated fresh each time.

**Q: Does caching reduce the number of tokens?**
No. The count is the same, but cached tokens cost about a tenth. So it doesn't free the context window; for that I trim or summarise old messages.

**Q: How do you order a prompt for caching?**
Stable first, changing last: rules, customer details, chat so far, new question. The match runs from the first token and stops at the first difference.

**Q: Your cache hit rate is zero. What do you check?**
Whether something early in the prompt changes on each call, whether the prompt is long enough, and whether the cache has expired.

**Q: If the cache expires, does the chatbot lose the conversation?**
No. The app stores the history and sends it on every call. That call just costs more and may be slower.

**Q: How do you build a multi-turn chat?**
I keep a list of messages. After each call I add the user's question and the model's reply with the role assistant, then send the whole list on the next call.

**Q: You send a list of messages. What does the model actually see?**
One sequence of tokens. The provider joins the messages in order and adds a marker for each role.

---

## Episode 09 — Prompt chaining

**Remember**
- **Picture: an assembly line.** Split the work, do one job, check it, pass it on.
- **One job: one prompt. Several jobs that depend on each other: a chain.**
- **Fact: Python gate. Quality: LLM gate.**
- **Before a retry, ask: can a retry fix this?**
- **In a chain the developer decides the steps; in an agent the model does.**

**Q: What is prompt chaining?**
I split a big task into small LLM calls, one job each, and each output feeds the next. I can see every step, so I can find and fix the one that broke.

**Q: When would you not use a chain?**
When the prompt does one job. Each extra call adds cost and waiting time, and an early mistake is carried forward.

**Q: A chain gives a bad final answer. How do you debug it?**
I start at the last step and check its input. If the input is right, that step is the problem; if not, I go back one step and repeat.

**Q: What is a gate, and when is it Python or an LLM?**
A check between two steps. A fact, such as 8 digits, is checked in Python; quality, such as politeness, needs an LLM check.

**Q: A step returns nothing. Do you retry?**
Only if a retry can fix it. If the model missed the value, I retry once or twice, then hand over to a person. If it was never in the input, I ask the user.

**Q: Chain or agent, how do you choose?**
If I know the steps in advance, a chain: it's cheaper and easier to test. If the steps depend on what the model finds, an agent.

**Q: In an agent, who runs the tools?**
My code. The model only asks for a tool; the program runs it and sends the result back.

---

## Episode 10 — Streaming

**Remember**
- **Loop over the stream, open the chunk, read the text, show it, save it.**
- **Faster first token; same total time, same cost.**
- **Stream only if a person is reading and nothing must be checked first.**
- **No `done` message: the reply is incomplete.**

**Q: What does streaming improve, and what stays the same?**
The time to first token, which is what the user feels. The total time and the cost stay about the same, because the tokens are the same.

**Q: When do you stream a reply, and when not?**
I stream when a person is reading and the text doesn't need a check first. For JSON, background jobs or checked answers, I wait for the full reply.

**Q: What's the downside of streaming?**
The user sees the text before I can check it, and a failure can leave half an answer on screen.

**Q: How do you read a streamed reply in code?**
I pass stream=True, loop over the stream, take delta.content from each chunk, show it, and save it so I have the full reply for the history.

**Q: How do you stream a reply to a browser?**
With Server-Sent Events. The server keeps one response open and sends each piece as it arrives, then a done message with the token usage.

**Q: The stream breaks halfway. What should the app do?**
No done message means the reply is incomplete. I tell the user and offer a retry, and the new answer replaces the half one.
