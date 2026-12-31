"""Warm-up 4, 5 minutes, from memory. Don't open the older warm-ups.

Write ask(question, max_tokens): one typed LLM call with a retry.
  - 3 tries. Reply cut off: make the limit 4 times bigger and try again.
  - All tries used up: raise an error.
Model: gpt-6-luna. Imports and client included.
"""

from dotenv import load_dotenv
from openai import OpenAI, LengthFinishReasonError
from pydantic import BaseModel

load_dotenv()
client = OpenAI()

MODEL = 'gpt-6-luna'

class Answer(BaseModel):
    text:str

def ask(question, max_tokens):
    for i in range(3):
        try:
            response = client.chat.completions.parse(
                messages=[
                    {
                        'role':'system',
                        'content': 'Reply in detail with long answer'

                    },
                    {
                        'role':'user',
                        'content': question
                    }
                ],
                model=MODEL,
                max_completion_tokens=max_tokens,
                response_format=Answer
            )
        except LengthFinishReasonError:
            print(f"Increasing max limit")
            max_tokens=max_tokens*4
            continue

        return response.choices[0].message.parsed

    raise RuntimeError('Still failing...')



print(ask("What is an API? Long sentence.", max_tokens=5))
