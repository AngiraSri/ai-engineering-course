"""Ep 06, piece 1: job description (text) in, JobD object out."""

# 1. Imports and setup (client, model)
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

load_dotenv()
client = OpenAI()

MODEL='gpt-6-luna'


# The job description is invented. No real company.
JOB_TEXT = """
We are hiring a Backend Developer for our Pune office.
You will build and maintain REST APIs, review code and fix production issues.
You must know Python, SQL and Git, and have at least 3 years of experience.
Docker and Azure are nice to have.
A bachelor's degree in computer science or a related field is required.
Our team works in two-week sprints and has a free lunch on Fridays.
"""

# 2. The system prompt
SYSTEM_PROMPT = """
You extract facts from job descriptions.
Use only what the text says. Do not guess or add anything.
Keep must-have skills and nice-to-have skills separate.
"""


# 3. The JobD class: you decide the fields

class JobD(BaseModel):
    position: str
    location: str
    work_responsibility: str
    required_skills: list[str]
    option_skills: list[str]
    degree: str
    minimum_experience: int | None = Field(default=None, description="Minimum years of experience required")


# 4. The LLM call: JOB_TEXT in, JobD out

def parse_job():
    messages=[
       {"role":"system", "content":SYSTEM_PROMPT},
       {"role":"user", "content": JOB_TEXT}
    ]

    response=client.chat.completions.parse(
        model=MODEL,
        messages=messages,
        response_format=JobD,
        max_completion_tokens=4000
    )

    return response


# 5. Print two fields separately

llm_response = parse_job()
job_object = llm_response.choices[0].message.parsed

print(job_object.model_dump_json(indent=2))