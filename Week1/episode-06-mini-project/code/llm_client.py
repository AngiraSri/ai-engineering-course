"""The one place every LLM call goes through."""

from dotenv import load_dotenv
from openai import LengthFinishReasonError, OpenAI

from config import MODEL

load_dotenv()
client = OpenAI()


def ask_llm(system_prompt: str, user_prompt: str, schema, max_tokens: int = 4000):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    # Fill in the 5 blanks: replace each ____ (the number says which one).
    for attempt in range(3):  # 1
        try:
            response = client.chat.completions.parse(
                model=MODEL,
                messages=messages,
                response_format=schema,
                max_completion_tokens=max_tokens,
            )
        except LengthFinishReasonError:  # 2
            max_tokens = max_tokens*2  # 3
            continue  # go back to the top of the loop and try again

        parsed = response.choices[0].message.parsed
        if parsed is None:  # 4
            raise RuntimeError("The model refused to answer")
        return parsed

    raise RuntimeError(f"Reply cut off {attempt + 1} times, last limit {max_tokens // 2}")  # 5
