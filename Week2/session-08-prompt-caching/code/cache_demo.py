"""Session 8: does the order of the prompt change what we pay?

Your part: 1) build_good()   2) show_usage()
"""

from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

# B: company rules, the same for everyone (about 1,900 tokens)
RULES = "You are a support assistant. Reply in one short line.\n" + "\n".join(
    f"Rule {i}: if the ticket mentions topic {i}, put it in group {i % 7} and reply politely."
    for i in range(90)
)
# C: the same for this customer
CUSTOMER = "Customer: Ravi, Gold plan."


def build_bad(question: str, history: list) -> list:
    """The changing piece (the time) comes first."""
    now = datetime.now().isoformat()
    return (
        [{"role": "system", "content": f"Time: {now}\n{RULES}\n{CUSTOMER}"}]
        + history
        + [{"role": "user", "content": question}]
    )


def build_good(question: str, history: list) -> list:
    """TODO 1: same pieces, better order. The time must still be sent, but where?"""
    now = datetime.now().isoformat()
    return (
        [{"role": "system", "content": f"{RULES}\n{CUSTOMER}"}]+
        history+
        [{"role": "user", "content": f"{question}\n{now}"}]
    )


def show_usage(response) -> None:
    """TODO 2: print the total input tokens and how many came from the cache."""
    print(f"Total input tokens --{response.usage.prompt_tokens}")
    print(f"Cached Toekns --{response.usage.prompt_tokens_details.cached_tokens}")



def run(name: str, build) -> None:
    print(f"\n{name}")
    history = []
    for question in ["Topic 3?", "And topic 9?", "And topic 20?"]:
        messages = build(question, history)
        response = client.chat.completions.create(
            model="gpt-6-luna", messages=messages, max_completion_tokens=400
        )
        show_usage(response)
        history = messages[1:] + [
            {"role": "assistant", "content": response.choices[0].message.content}
        ]


run("BAD ORDER", build_bad)
run("GOOD ORDER", build_good)
