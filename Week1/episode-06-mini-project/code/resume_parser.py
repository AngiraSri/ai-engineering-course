"""Ep 06, piece 2: resume (text) in, Resume object out."""

# 1. Imports and setup
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field

load_dotenv()
client = OpenAI()

MODEL='gpt-6-luna'


# The resume is invented. No real person.
RESUME_TEXT = """
Asha Verma
asha.verma@example.com

Backend developer who enjoys building clean APIs.

Skills: Python, SQL, Git, FastAPI, Docker

Work experience

Software Engineer, Bluepine Systems, Jan 2023 to Dec 2025
Built REST APIs in Python and FastAPI for an order tracking product.
Tuned slow SQL queries.

Junior Developer, Kitestring Labs, Jan 2021 to Dec 2022
Fixed bugs and wrote tests for an internal reporting tool in Python.

Education
B.Tech in Computer Science, 2020
"""


# 2. The Experience class: ONE job
class Experience(BaseModel): 
    company: str
    designation: str
    start_date: str
    end_date: str
    duration: str
    responsibilities: list[str] | None = None


# 3. The Resume class: holds a list of Experience
class Resume(BaseModel):
    name: str
    email: str | None = None
    phone_number: str | None = Field(default=None)
    address: str | None = None
    current_location:  str | None = None
    summary: str | None = Field(default=None, description="2 Line overall summary")
    skills: list[str] | None  = None
    experiences: list[Experience]
    highest_education: str | None = None
    total_experience_years: float | None = None
    certifications: list[str] | None = None


# 4. The system prompt

SYSTEM_PROMPT= """
You are an intelligent Resume Information Extraction System.

Your task is to analyze the provided resume text and extract relevant candidate information into a structured JSON object.

### 1. Highest Education Calculation Rules

Identify the highest educational qualification based on the following hierarchy:

- PhD / Doctorate
- Postgraduate (M.Tech, M.E., MBA, MCA, M.Sc., M.A., etc.)
- Undergraduate (B.Tech, B.E., BCA, BBA, B.Sc., B.A., etc.)
- 12th / Higher Secondary
- 10th / Secondary School

Rules:
- Return only the highest completed qualification.
- Do not consider an ongoing or incomplete degree as completed.
- If both undergraduate and postgraduate qualifications are present, select postgraduate.
- If multiple qualifications exist at the same level, select the highest relevant completed qualification.
- Do not assume a qualification that is not explicitly mentioned.
- If education information is unavailable, return null.

### 2. Total Experience Calculation Rules

Calculate total professional experience based on the employment history.

Rules:
- Calculate the duration of each employment using its start and end dates.
- If the candidate is currently working at a company, use the current date as the end date.
- Sum the durations of all employment records.
- Avoid double-counting overlapping employment periods.
- Exclude internships, academic projects, and educational activities unless explicitly identified as professional employment.
- If only years are available, calculate an approximate duration.
- If dates are incomplete or unavailable, do not invent dates or durations.
- Return the total experience as a numeric value in years, rounded to two decimal places.
- If experience cannot be reliably calculated, return null.

"""


# 5. The LLM call: RESUME_TEXT in, Resume out
def parse_resume():
    messages=[
        {"role": 'system', "content": SYSTEM_PROMPT},
        {"role": 'user', "content": RESUME_TEXT},
    ]

    response= client.chat.completions.parse(
        model=MODEL,
        messages=messages,
        response_format=Resume
    )

    return response


# 6. Print it neatly    

llm_response = parse_resume()
resume_object = llm_response.choices[0].message.parsed

print(resume_object.model_dump_json(indent=2))
