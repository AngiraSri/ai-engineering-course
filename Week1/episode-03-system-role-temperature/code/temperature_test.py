"""Ep 03 build: same prompt, three temperatures, three runs each.

Goal: see with your own eyes what temperature changes (variety between runs)
and what it doesn't (whether the answer is right).

You fill in every TODO. Run it from the repo root:
    uv run python "Week1/episode-03-system-role-temperature/code/temperature_test.py"
"""

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

model = "gpt-4o-mini"

# TODO 1: write a system message that sets one standing rule
# (e.g. a length or format rule). Keep it the same for every call.
SYSTEM = "Always reply in bullet points. And don't give more than 3 bullet points."

# TODO 2: write ONE user prompt where variety would be visible,
# e.g. "Suggest a subject line for an email about a delayed release."
PROMPT = "Give me 5 reasons why we should take care of health."

TEMPERATURES = [0, 0.7, 1.2]
RUNS = 3


def ask(temperature: float) -> str:
    # TODO 3: build the messages list (system + user) and call
    # client.chat.completions.create(...) with model, messages and temperature.
    # Return only the text of the answer.
    messages = [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": PROMPT},
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature
    )

    return response.choices[0].message.content



# TODO 4: loop over TEMPERATURES, and for each one call ask() RUNS times.
# Print the temperature once, then each run's answer on its own line,
# so the three runs for one temperature sit together and are easy to compare.

for temperature in TEMPERATURES:
    print(f"\nTemperature: {temperature}")
    print("-" * 50)

    for run in range(RUNS):
        answer = ask(temperature)
        print(f"\nRun {run + 1}:")
        print(answer)