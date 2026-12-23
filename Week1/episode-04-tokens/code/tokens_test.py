import tiktoken
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

MODEL = "gpt-4o-mini"
PROMPT = "Explain what a context window is."
system_message = "You are an intelligent system."


def ask(prompt: str, limit: int):
    # TODO 1: build the messages list (one system, one user)
    # TODO 2: call the API with model, messages and max_tokens=limit
    # TODO 3: return the WHOLE response (not just the text)
    
	messages = [
		{'role': 'system', 'content': system_message},
		{'role': 'user', 'content': prompt},
	]
	
	response = client.chat.completions.create(
		model=MODEL,
		messages=messages,
		max_tokens=limit
	)
	
	return response


encoder = tiktoken.encoding_for_model(MODEL)
print("Tokens in my prompt text:", len(encoder.encode(PROMPT)))

for limit in [20, 500]:
    response = ask(PROMPT, limit)
    print(f"\n--- max_tokens = {limit} ---")
    # TODO 4: print the reply text
    # TODO 5: print the finish_reason (it sits next to .message on choices[0])
    # TODO 6: print the prompt, completion and total tokens (they are on response.usage)
	
    print(response.choices[0].message.content)
    print(response.choices[0].finish_reason)
    print(response.usage.prompt_tokens, response.usage.completion_tokens, response.usage.total_tokens)
	
	
	
