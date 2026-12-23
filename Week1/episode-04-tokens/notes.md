# Episode 04 — Tokens explained

| | |
|---|---|
| **Week** | 1 |
| **Date completed** | 2026-12-23 (plan session s02, over two days) |
| **Source notes** | [source-notes.md](source-notes.md) ([video](https://www.youtube.com/watch?v=e7oU6ZCvRrw)) |
| **Code** | [code/tokens_test.py](code/tokens_test.py) |
| **Confidence** | 3–3.5/5 (own rating) |

## Concepts

### Token
A common chunk of text mapped to a number. The tokenizer turns text into numbers before the model and numbers back
into text after it. Common words are often 1 token; rare names split into several, so they cost more.

### What is counted as input
Picture: a courier charges for the letter, the envelope and the label, not just the letter.

```
question 7 + system message 6 + chat wrapper 11 = prompt_tokens 24
```

In a real chat the resent history is added too. The system message is paid for on every call.

### `max_tokens` and `finish_reason`
`max_tokens` caps the output only. It cuts; it doesn't tell the model to be brief. `finish_reason` says how it ended:
`stop` = finished, `length` = cut off. You pay for the tokens produced, not for the cap.

## Same idea, different names

| Idea | OpenAI Chat Completions | Claude |
|---|---|---|
| Reply text | `response.choices[0].message.content` | `response.content[0].text` |
| Why it ended | `choices[0].finish_reason`: `stop` / `length` | `stop_reason`: `end_turn` / `max_tokens` |
| Input tokens | `usage.prompt_tokens` | `usage.input_tokens` |
| Output tokens | `usage.completion_tokens` | `usage.output_tokens` |

Remember the ideas; look the names up.

## Where this is in my work

Covered in the session; kept out of this repo on purpose. The idea it led to is on the work board.

## Gotchas and mistakes

- **Tabs and spaces look the same but don't mix** in one block: `TabError`. The course folder now always inserts 4 spaces.
- **Small and capital letters are different names.** `ask()` used the global `PROMPT` instead of its parameter `prompt`.
  No error, just the wrong question sent once the two differ.
- **Open the bigger box first:** `response` → `choices[0]` → `message` → `content`.

## Verification

- [x] Code runs, output checked against the predictions
- [ ] Core call from a blank page: next session
