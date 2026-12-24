import time

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

# Dollars per 1 million tokens: (input, output). Checked 2026-12-24.
PRICES = {
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-6-luna": (0.10, 0.50),
}

SYSTEM = "Reply with one word: positive or negative."
COMMENT = "The delivery was late but the support team fixed everything quickly."


def ask(model, prompt, limit):
    # TODO 1: build the messages (SYSTEM + prompt), call the API, return the whole response
    messages = [
        {'role':'system', 'content':SYSTEM},
        {'role':'user', 'content':prompt},
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_completion_tokens=limit
    )

    return response


for model, (price_in, price_out) in PRICES.items():
    start = time.perf_counter()
    response = ask(model, COMMENT, 300)
    seconds = time.perf_counter() - start

    print(f"\n--- {model} ---")
    print(f"Time: {seconds:.1f}s")
    # TODO 2: print the reply text and the finish reason

    print(f"\n Reply Text -- {response.choices[0].message.content}")
    print(f"\n Finish Reason -- {response.choices[0].finish_reason}")


    # TODO 3: print the input tokens and the output tokens

    input_token = response.usage.prompt_tokens
    output_token = response.usage.completion_tokens
    hidden_thinking_token = response.usage.completion_tokens_details.reasoning_tokens

    print(f"\n Input Token -- {input_token}")
    print(f"\n Output Token -- {output_token}")
    print(f"\n Hidden Reasoning Token -- {hidden_thinking_token}")



    # TODO 4: work out the cost of this call in dollars and print it
    #         (prices are per 1 million tokens; print with :.8f to see small numbers)

    price_for_input = input_token*price_in/1000000
    price_for_output = output_token*price_out/1000000

    total_price = price_for_input+price_for_output

    print(f"total price for the call {total_price:.8f}$")

    
