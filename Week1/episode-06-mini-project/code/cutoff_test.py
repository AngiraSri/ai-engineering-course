"""Forces a cut-off reply: 10 tokens, then 20, are both far too few."""

from base_model_classes.job_description import JobD
from input import JOB_TEXT
from llm_client import ask_llm
from prompts import JOB_PARSER_SYSTEM_PROMPT

print(ask_llm(JOB_PARSER_SYSTEM_PROMPT, JOB_TEXT, JobD, max_tokens=10))
