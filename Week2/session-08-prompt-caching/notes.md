# Plan session 8 — Prompt caching

| | |
|---|---|
| **Week** | 2 (reading session, no episode) |
| **Date completed** | 2026-12-30 (second session of the day) |
| **Sources** | [OpenAI prompt caching](https://developers.openai.com/api/docs/guides/prompt-caching), [OpenAI pricing](https://developers.openai.com/api/docs/pricing), [Claude prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching), read 2026-12-30 |
| **Code** | [code/cache_demo.py](code/cache_demo.py), [code/warmup_3.py](code/warmup_3.py) |
| **Assessment** | [assessment.md](assessment.md) |

## Concepts

### What it is
The provider keeps the already-processed **start** of a prompt. When the next call starts the same way, that part is cheaper and
faster. Picture: the chef keeps the rule book open on the counter and reads only the new order slip.

```
Call 1:  [B C Q1]                         all new, saved
Call 2:  [B C Q1] [reply1 Q2]             first part cached, rest new and saved
Call 3:  [B C Q1 reply1 Q2] [reply2 Q3]   the cached part grows with the chat
```

It saves on the first call; the benefit starts on the second. The answer is still generated fresh every time.

### Order decides everything
The match runs from the first token and stops at the first difference. **Stable first, changing last:**
rules → customer → chat so far → new question (with the time, if it's needed).

`cache_demo.py`, `gpt-6-luna`, 2026-12-30:

| | Bad order (time first): total / cached | Good order: total / cached |
|---|---|---|
| Call 1 | 2,032 / 0 | 2,028 / 0 |
| Call 2 | 2,059 / 0 | 2,078 / 2,025 |
| Call 3 | 2,086 / 0 | 2,127 / 2,075 |

### Cheaper: same tokens, lower price
`gpt-6-luna` input per 1M tokens: normal $0.10, cached $0.01, new and saved to the cache $0.125. The token count doesn't drop, so
caching doesn't free the context window. Trim or summarise for that. Faster: only the reading, not the writing.

### OpenAI and Claude

| | OpenAI | Claude |
|---|---|---|
| Start it | Automatic | `cache_control` |
| Minimum | 1,024 tokens | 512 to 4,096, by model |
| Kept for (default) | 30 minutes (GPT-5.6 and later) | 5 minutes, restarted by each use |
| Field to check | `usage.prompt_tokens_details.cached_tokens` | `usage.cache_read_input_tokens` |

The OpenAI page doesn't name `gpt-6-luna` in its rules; our runs behaved as described.

### The cache is not memory
The app stores the history and sends it on every call. An expired cache costs more; nothing is forgotten.

### How the chat is built (learner's question)
Ask → get the reply → add question and reply (`role: "assistant"`) to the history → ask again. We send a list; the provider turns
it into one sequence of tokens with a marker for each role.

## Zero cache hits: what to check
1. Does something early in the prompt change on each call?
2. Is the prompt long enough?
3. Has the cache expired?

## Gotchas and mistakes
- **`+ [now]` added plain text to the messages list.** 400 error: `messages[2]: expected an object, but got a string`. The time belongs inside a message's content.
- **Comma = one item in. `+` = join two lists.** `[system, history, user]` puts a list inside a list.
- **`for i into range(3)`**: it's `in`, and the line ends with a colon.
