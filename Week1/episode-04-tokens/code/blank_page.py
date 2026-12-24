from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"

def ask(prompt, limit, temp):
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=temp,
        max_tokens=limit
    )

    return response


llmresponse =  ask('How is Virat Kohli', 500, 1)

print(f"Reply text ---------, {llmresponse.choices[0].message.content}")
print(f"Finish Reason---------, {llmresponse.choices[0].finish_reason}")
print(f"Token Usages---------, {llmresponse.usage.prompt_tokens, llmresponse.usage.completion_tokens, llmresponse.usage.total_tokens}")
