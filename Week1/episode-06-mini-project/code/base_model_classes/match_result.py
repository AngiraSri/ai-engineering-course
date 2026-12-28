from pydantic import BaseModel, Field


class MatchResult(BaseModel): 
    matching_skills: list[str] 
    missing_skills: list[str] = Field(description="Skills from the job's required_skills that are not in the resume. Leave out optional skills and responsibilities.")
    experience_summary: str
    relevant_work: str
    verdict: str
    score: int = Field(description="Match score from 0 (no match) to 100 (meets every requirement)")
