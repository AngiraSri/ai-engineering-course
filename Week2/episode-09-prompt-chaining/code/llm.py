"""The one place every LLM call goes through: typed call, with a retry when the reply is cut off."""

from dotenv import load_dotenv
from openai import LengthFinishReasonError, OpenAI

load_dotenv()
client = OpenAI()

MODEL = "gpt-6-luna"


def ask_llm(system_prompt: str, user_prompt: str, schema, max_tokens: int = 4000):
    for attempt in range(3):
        try:
            response = client.chat.completions.parse(
                model=MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                response_format=schema,
                max_completion_tokens=max_tokens,
            )
        except LengthFinishReasonError:
            print(f"  cut off at {max_tokens} tokens, trying again with {max_tokens * 4}")
            max_tokens = max_tokens * 4
            continue

        return response.choices[0].message.parsed

    raise RuntimeError("Reply still cut off after 3 tries")
