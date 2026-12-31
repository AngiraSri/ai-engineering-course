"""Warm-up 5, 5 minutes, from memory. Don't open the older warm-ups.

Write ask(question, max_tokens): one typed LLM call with a retry. Model: gpt-6-luna.

The plan in words:
  1. Loop: 3 tries.
  2. try: the typed call (the one that takes a class), with model, messages, the class, and the token limit.
  3. except: the reply was cut off -> make the limit 4 times bigger, go to the next try.
  4. The call worked -> return the object, not the text.
  5. After the loop, not inside it -> raise an error.
"""

from dotenv import load_dotenv
from openai import LengthFinishReasonError, OpenAI
from pydantic import BaseModel

load_dotenv()
client = OpenAI()


class Answer(BaseModel):
    text: str

MODEL = "gpt-6-luna"


# Write ask() here

def ask(question, max_tokens) -> Answer:
    for i in range(3):
        try:
            response= client.chat.completions.parse(
                model = MODEL,
                messages=[
                    {'role':'system', 'content': 'Reply in detail. Alteast 10 lines'},
                    {'role':'user', 'content': question}
                ],
                max_completion_tokens=max_tokens,
                response_format=Answer
            )
        except LengthFinishReasonError:
            print(f"Retry")
            max_tokens= max_tokens*4
            continue

        return response.choices[0].message.parsed

    raise RuntimeError("Still failing")




# When it's ready, remove the # below and run: uv run warmup_5.py
print(ask("What is an API? Two sentences.", max_tokens=10))
