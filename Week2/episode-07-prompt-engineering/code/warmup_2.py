"""Warm-up, 5 minutes, from memory. Don't open warmup.py.

Yesterday: 4 blanks. Today: 6 blanks, and the imports again.
Part 1: write the import lines, load the .env file, create the client.
        (needed: BaseModel, load_dotenv, OpenAI, LengthFinishReasonError)
Part 2: replace each ____ (one or more words each).
"""

# Part 1: write it here
from dotenv import load_dotenv
from openai import OpenAI, LengthFinishReasonError
from pydantic import BaseModel

load_dotenv()
client = OpenAI()


# Part 2
class Answer(BaseModel):
    text: str


def ask(question: str, max_tokens: int) -> Answer:
    for attempt in range(3):  # 1: three tries
        try:  # 2
            response = client.chat.completions.parse(
                model="gpt-6-luna",
                messages=[{"role": "user", "content": question}],
                response_format=Answer,  # 3
                max_completion_tokens=max_tokens,
            )
        except LengthFinishReasonError:  # 4
            print(f"Cut off at {max_tokens} tokens")
            max_tokens = max_tokens * 4
            continue

        return response.choices[0].message.parsed  # 5: the typed answer inside the response
    raise RuntimeError("Still cut off after 3 tries")  # 6


print(ask("What is an API? Long sentence.", max_tokens=10))
