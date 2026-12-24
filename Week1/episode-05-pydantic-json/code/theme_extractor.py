from typing import Literal

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError

load_dotenv()
client = OpenAI()

MODEL = "gpt-6-luna"
COMMENT = "Hi, I'm Ravi from Delhi. Delivery took 9 days and support never answered. Very upset."


# TODO 1: write the Theme class (the guard): name, summary, sentiment

class Theme(BaseModel):
    name:str
    summary:str
    sentiment:Literal['positive', 'negative', 'neutral']


# TODO 2: write the system prompt. It must do two things:
#         ask for JSON, and include the schema: Theme.model_json_schema()

SYSTEM = f"""
You are an intelligent customer feedback analysis system.

Your task is to analyze the customer comment provided as input
and extract the following information:

1. Theme: Identify the primary topic or theme discussed in the comment.
2. Summary: Provide a concise summary of the customer's feedback.
3. Sentiment: Classify the overall sentiment as Positive, Negative, or Neutral.

Return the output strictly in JSON format, following this schema:

{Theme.model_json_schema()}

Do not include any additional text, explanations, or Markdown formatting.
"""


def ask(prompt):
    # TODO 3: build the messages, call the API and return only the reply TEXT.
    #         New parameter in the call: response_format={"type": "json_object"}
    
    messages=[
        {'role':'system', 'content': SYSTEM},
        {'role':'user', 'content': prompt}
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_completion_tokens=500,
        response_format={"type":"json_object"}
    )

    return response.choices[0].message.content


def check(text):
    try:
        theme = Theme.model_validate_json(text)
        print("PASS:", theme.name, "|", theme.summary, "|", theme.sentiment)
    except ValidationError as error:
        print("FAIL:", error)


print("--- real reply ---")
reply = ask(COMMENT)
print(reply)
check(reply)

print("\n--- bad reply ---")
check('{"name": "Slow delivery", "sentiment": "angry"}')
