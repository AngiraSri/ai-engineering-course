"""Ep 06, piece 1: job description (text) in, JobD object out."""

from base_model_classes.job_description import JobD
from llm_client import ask_llm
from prompts import JOB_PARSER_SYSTEM_PROMPT


def parse_job(job_text: str) -> JobD:
    return ask_llm(JOB_PARSER_SYSTEM_PROMPT, job_text, JobD)
