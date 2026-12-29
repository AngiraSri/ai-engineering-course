"""Warm-up, 5 minutes, from memory. Don't open yesterday's files.

Part 1: write the import lines, load the .env file, create the client.
        (needed: BaseModel, load_dotenv, OpenAI, LengthFinishReasonError)
Part 2: replace each ____ (4 blanks).
"""

# Part 1: write it here
from dotenv import load_dotenv
from openai import OpenAI, LengthFinishReasonError
from pydantic import BaseModel

load_dotenv()
client= OpenAI()



# Part 2
class Answer(BaseModel):
    text: str


def ask(question: str, max_tokens: int) -> Answer:
    for attempt in range(3):
        try:  # 1
            response = client.chat.completions.parse(
                model="gpt-6-luna",
                messages=[{"role": "user", "content": question}],
                response_format=Answer,
                max_completion_tokens=max_tokens,
            )
        except LengthFinishReasonError:  # 2
            print(f"Cut off at {max_tokens} tokens")
            max_tokens = max_tokens * 4
            continue  # 3: go back to the top of the loop

        return response.choices[0].message.parsed
    raise RuntimeError("Still cut off after 3 tries")  # 4


print(ask("What is an API? Long sentence.", max_tokens=10))
