# Ep 03 — source notes (from the lecture transcript)

**Video:** "Ep 03: I Love You! System Role + Temperature", Padho with Pratyush, 27:22 —
https://www.youtube.com/watch?v=aF0IK2sIQyY (playlist: https://www.youtube.com/playlist?list=PLW4OpyGE0RdY)

Claude read the full transcript (Hindi, auto captions) on 2026-12-21 and wrote these notes in English. Not the
learner's notes (theirs were handwritten), and not a verbatim copy.

## What the lecture says, by timestamp

- **0:00–3:30 The hook.** Saying the same line to a partner and to your manager gets very different replies: the
  reply depends on the *relationship* (= system role). Asking two friends "how do I score well in exams" gets "study"
  from a cautious one and a wild idea from a reckless one: the reply depends on *personality* (= temperature). Both are
  common AI interview questions, and many people only pass the parameters without knowing the difference.
- **3:30–6:50 Roles.** Three roles: user (you), assistant (the model's answer), system. The system message tells the
  model who it is and what its relationship to you is, for the whole chat until told otherwise. Without it the reply
  is generic. Same user message + system "you are my girlfriend" vs "you are my office colleague" = very different
  replies.
- **6:50–10:50 Real-world use of system.** A company doesn't have one kind of employee: developer, architect, manager
  each have a different job. With system prompts you can make several clients with different jobs ("senior
  architect" talks security and maintainability; "junior developer" talks the off-by-one bug). Without a system role,
  every agent would be the same generic assistant.
- **10:50–13:10 Temperature, and LLMs as prediction machines.** LLMs aren't truth-telling machines like a search
  engine; they predict the next word. Analogy: a toddler who only knows the days of the week says "Tuesday" after
  "Sunday, Monday" and may even say "Friday" after "January, February". Temperature changes how adventurous that
  prediction is.
- **13:10–15:55 The range.** 0 = the safest, most obvious prediction; 2 (the usual maximum) = very creative / random.
  Food-app names: low temperature gives plain names, 1 gives a twist on a real word, 2 gives a made-up word.
- **15:55–18:30 Real-world use of temperature.** A doctor's assistant needs low randomness (stay close to facts); a
  storyteller or brand-naming agent needs high. Recap: system = the model's role/relationship; temperature = its
  "personality", the degree of randomness the use case needs.
- **18:30–22:40 Setup demo.** New `day2` folder with `uv init`, copy `.env`, new venv, `uv add groq`. Several typos on
  screen, kept on purpose: read the error, check your own command, most errors are human errors.
- **22:40–24:40 System demo.** Adds a `{"role": "system", ...}` dict *before* the user message (order matters).
  "Loving girlfriend" vs "strict office colleague who is also my manager" for the same user line: warm reply vs a
  shocked HR-policy reply.
- **24:40–27:22 Temperature demo.** System "brand manager who suggests names for my food brand"; tries no temperature,
  then 1, then 2; asks for one name only; at 3 the API rejects it (range 0–2). For a clothing brand the low and high
  temperature names differ, and the lecturer notes it's not entirely predictable.

## Currency check (tutor)

- **The lecture uses Groq** (`from groq import Groq`); this course uses OpenAI `gpt-4o-mini`. Same call shape.
- **Error in the lecture: "with no temperature passed, the default is 0."** Not true for OpenAI, whose default is 1,
  and Groq documents the same default. So the lecture's "default" run was really the temperature 1 run. If you want
  safe/low, pass it explicitly.
- **Not in the lecture:** newer reasoning models (Claude 5.5) reject non-default temperature altogether.
- The system-message-first ordering, the 0–2 range and the "prediction, not truth" framing are all still correct.
