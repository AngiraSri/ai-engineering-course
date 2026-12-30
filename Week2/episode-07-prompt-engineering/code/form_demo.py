"""A class is a blank form. An object is a filled form. No AI call here, so it runs at once."""

from pydantic import BaseModel
from typing import Literal


class Ticket(BaseModel):        # the blank form
    categories: list[Literal["billing", "technical", "return"]]       # one box on it: "a list of texts"


first = Ticket(categories=["billing"])        # fill one form
print("first: ", first)

second = Ticket(categories=["free_laptop"])   # fill another form
print("second:", second)
