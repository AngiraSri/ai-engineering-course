# Episode 10 — Streaming

| | |
|---|---|
| **Week** | 2 (plan session 10) |
| **Date completed** | 2026-12-31 |
| **Source** | [video](https://www.youtube.com/watch?v=U9za_updCsw), [source notes](source-notes.md) |
| **Code** | [code/stream_reply.py](code/stream_reply.py), [code/warmup_5.py](code/warmup_5.py) |
| **Assessment** | [assessment.md](assessment.md) |

**The picture in one line (the learner's own):** loop over the stream, open the chunk, read the text, show it, save it.

## Concepts

### What streaming changes
The reply arrives in small pieces (chunks) while the model writes it. The **time to first token (TTFT)** gets shorter; the total time and the cost stay
about the same, because the tokens are the same.
**Analogy:** a restaurant that brings the starter at 10 minutes instead of everything at 30. The kitchen isn't faster, but it feels fast.
Measured here: first piece 2.0–2.5 s, whole reply 4.6–5.6 s.

### The code
`stream=True` gives a stream to loop over, not a finished `response`.

```
response                             stream
└── choices[0]                       ├── chunk 1 → choices[0].delta.content → "The"
    └── message                      ├── chunk 2 → choices[0].delta.content → " internet"
        └── content                  └── ...
```

`stream` is the belt, a chunk is one box on it, `text` is what's inside, `pieces` is the shelf. A delta is never sent twice, so keep it:
the full reply is needed for the chat history. `flush=True` shows each piece at once; `end=""` keeps them on one line.

### When to stream: two questions (the second is not in the video)
```
Is a person reading it as it arrives?   no  → don't stream
              │ yes
Must it be checked before they see it?  yes → don't stream
              │ no
           Stream it
```

### What gets harder (not in the video)
The user reads the text before the code has the full reply. So a gate comes too late, and a break halfway leaves half an answer on screen: say so and
offer "Try again", replacing the half answer.

### To the browser: Server-Sent Events (not in the video)
Same loop, but the piece is **sent** instead of printed. The server keeps one response open, writes a `token` message per piece, then `done`.
No `done` means the reply is incomplete.

```
model ── chunk ──► our loop: open, read text ── send ──► browser shows it
                              └── save ──► pieces
stream ends ──► loop ends ──► server sends "done" ──► browser stops waiting
```

## Gotchas and mistakes
- `for chunk in pieces` loops over my own empty list: no error, 0 characters.
- `stream.choices[0]` fails: `'Stream' object has no attribute 'choices'`. Open the chunk, not the stream.
- `delta`, not `message`, inside a chunk. Append the text, not the whole chunk: `"".join()` needs strings.

## Where this is in my work
Library Signals `backend/app/services/chat_stream.py`: loops over `stream.text_stream`, adds each piece to `full_answer`, sends it as a `token` message, and
ends with `done` plus the token counts. If the stream fails, the user gets an error message. If the model refuses, the half text is not kept as the answer.
`api/chat.py` returns it as `StreamingResponse(..., media_type="text/event-stream")`.
