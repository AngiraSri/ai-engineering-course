"""Ep 06, piece 2: resume (text) in, Resume object out."""

from base_model_classes.resume import Resume
from llm_client import ask_llm
from prompts import RESUME_PARSER_SYSTEM_PROMPT


def parse_resume(resume_text: str) -> Resume:
    return ask_llm(RESUME_PARSER_SYSTEM_PROMPT, resume_text, Resume)
