"""Warm-up, 5 minutes, from memory. Don't open the older warm-ups.

29 Dec: 4 blanks. This morning: 6 blanks. Now: only the plan in words.
Part 1: imports, load the .env file, create the client.
        (needed: BaseModel, load_dotenv, OpenAI, LengthFinishReasonError)
Part 2: write the body of ask().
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
    # Three tries:
    #   try the typed call (model "gpt-6-luna", max_completion_tokens=max_tokens)
    #   cut off?  print it, make max_tokens 4 times bigger, go round again
    #   worked?   return the typed answer
    # All three failed: raise a RuntimeError
    for i in range(3):
        try:
            response = client.chat.completions.parse(
                model='gpt-6-luna',
                max_completion_tokens=max_tokens,
                messages=[
                    {'role': 'system', 'content': 'Reply in long answer'},
                    {'role': 'user', 'content': question},
                ],
                response_format=Answer
            )
        except LengthFinishReasonError:
            print(f"Response got cut off becuase of the limit. Raising the limit and trying...")
            max_tokens= max_tokens*4
            continue

        return response.choices[0].message.parsed

    raise RuntimeError("Still getting error after 3 retries")



print(ask("What is an API? Long sentence.", max_tokens=10))
