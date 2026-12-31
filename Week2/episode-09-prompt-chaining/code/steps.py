"""Ready-made steps for the complaint chain. The emails are invented."""

import re

from pydantic import BaseModel

from llm import ask_llm


class Complaint(BaseModel):
    order_number: str | None
    problem: str


class Reply(BaseModel):
    text: str


def extract(email: str) -> Complaint:
    """LLM call 1: pull out the order number and the problem."""
    return ask_llm(
        "Extract the order number and the problem from the customer's email. "
        "Copy the order number exactly as written. If there is none, return null. Never guess.",
        email,
        Complaint,
    )


def write_reply(complaint: Complaint) -> str:
    """LLM call 2: write the reply, using the output of call 1."""
    reply = ask_llm(
        "You answer customer complaints. Write a polite reply of at most 3 sentences about this problem. "
        "Mention the order number. Do not promise a refund or a date.",
        complaint.model_dump_json(),
        Reply,
    )
    return reply.text


def email_has_number(email: str) -> bool:
    """Plain Python: is there an 8-digit number anywhere in the email?"""
    return re.search(r"\b\d{8}\b", email) is not None


ASK_CUSTOMER = "Please send us your 8-digit order number."
HUMAN = "Sent to a human agent."

EMAIL_GOOD = "Hi, my order 48213377 arrived with a broken lid. Please help. Asha"
EMAIL_NO_NUMBER = "Hi, my parcel arrived with a broken lid. Please help. Asha"
EMAIL_SHORT_NUMBER = "Hi, my order 48213 arrived with a broken lid. Please help. Asha"
