"""Week 1 review: one basic LLM call from memory. No imports from the other files.

System message: answer in one sentence.
User message:   What is an API?
Print 4 things: the answer, why it stopped, input tokens, output tokens.
Model: gpt-6-luna
"""


from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

MODEL = 'gpt-6-luna'

def call_llm():
    messages=[
        {'role':'system', 'content': 'Write once sentence.'},
        {'role':'user', 'content': 'What is an API?'}
    ]

    response= client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_completion_tokens=4000
    )

    print(f"answer: {response.choices[0].message.content}")
    print(f"why it stopped: {response.choices[0].finish_reason}")
    print(f"input tokens: {response.usage.prompt_tokens}")
    print(f"Output tokens: {response.usage.completion_tokens}")

call_llm()


    

