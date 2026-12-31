"""Ep 10: show the reply while it is being written. Fill in the 4 blanks: replace each ____."""

import time

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

MODEL = "gpt-6-luna"
QUESTION = "Explain how the internet works in about 250 words."


def stream_reply(question: str) -> str:
    start = time.perf_counter()
    first_piece_at = None
    pieces = []

    stream = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": question}],
        stream=True,  # 1: ask for the reply in pieces
    )

    for chunk in stream:  # 2: go through the pieces as they arrive
        text = chunk.choices[0].delta.content  # 3: only the NEW piece, not the whole message
        if text:  # some chunks carry no text
            if first_piece_at is None:
                first_piece_at = time.perf_counter() - start
            print(text, end="", flush=True)
            pieces.append(text)  # 4: keep it, so the full reply exists at the end

    total = time.perf_counter() - start
    if first_piece_at is not None:
        print(f"\n\nFirst piece: {first_piece_at:.1f} s | Whole reply: {total:.1f} s")
    return "".join(pieces)


if __name__ == "__main__":
    answer = stream_reply(QUESTION)
    print(f"Saved reply: {len(answer)} characters")
