# Ep 10, Streaming: source notes

Video: https://www.youtube.com/watch?v=U9za_updCsw (Padho with Pratyush, about 18.5 min, Hindi). Notes from the auto-captions, 31 Dec 2026.

| Time | What it says |
|---|---|
| 0:00–2:15 | Why no videos for a few days (his job); not part of the topic |
| 2:23–3:40 | What streaming is: ChatGPT shows a long answer bit by bit |
| 3:40–4:57 | Same idea as Netflix / YouTube: the video arrives in pieces while you watch |
| 4:57–6:43 | `stream=False` is the default: the whole answer at once. `stream=True`: small pieces, called chunks. Restaurant: starter, main course, dessert are chunks |
| 6:46–11:28 | Why: people judge speed by the first item, not the last. Starter after 10 min feels fast, though the main course still takes 30. Total time does not change |
| 11:28–13:33 | When not to: if code reads the output (JSON), half a JSON object can't be read. Stream for humans |
| 13:42–15:15 | Demo without streaming: a wait, then everything at once |
| 15:24–16:40 | Demo with streaming: `stream=True`, `for chunk in stream`, `chunk.choices[0].delta.content`, print with `end=""` and `flush=True` |
| 17:43–18:28 | Next: a chatbot project |

## Currency and accuracy check
- `stream=True` with `delta.content` is still current for Chat Completions.
- "Never stream JSON" is simplified: the pieces can be collected and parsed at the end. The rule is: don't parse half.
- The description promises time to first token, a multi-turn chatbot and token usage; the video itself does not show them.
- Not in the video: measuring time to first token, `stream_options={"include_usage": True}`, a stream that breaks halfway, how pieces reach a browser (SSE).

## Real example
- Library Signals `backend/app/services/chat_stream.py`: loops over `stream.text_stream`, collects the pieces in `full_answer`, and sends each one
  to the browser; `api/chat.py` returns `StreamingResponse(..., media_type="text/event-stream")`.
