"""Ep 09: complaint email -> extract -> gate -> write reply. You write the two functions."""

from steps import (
    ASK_CUSTOMER,
    EMAIL_GOOD,
    EMAIL_NO_NUMBER,
    EMAIL_SHORT_NUMBER,
    HUMAN,
    email_has_number,
    extract,
    write_reply,
)


# Fill in the 6 blanks: replace each ____ (the number says which one).


def is_valid(order_number: str | None) -> bool:
    return order_number is not None and order_number.isdigit() and len(order_number) == 8  # 1


def run_chain(email: str) -> str:
    # Step 1: LLM call 1
    complaint = extract(email)  # 2

    # The gate
    if not is_valid(complaint.order_number):  # 3
        if not email_has_number(email):
            return ASK_CUSTOMER  # 4: the number was never in the email
        complaint = extract(email)  # it is there, so the LLM missed it: try once more
        if not is_valid(complaint.order_number):
            return HUMAN  # 5: the retry failed too

    # Step 2: LLM call 2, it gets the output of step 1
    return write_reply(complaint)  # 6


if __name__ == "__main__":
    for email in [EMAIL_GOOD, EMAIL_NO_NUMBER, EMAIL_SHORT_NUMBER]:
        print("EMAIL:", email)
        print("RESULT:", run_chain(email))
        print()
