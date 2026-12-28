from pydantic import BaseModel, Field

class JobD(BaseModel):
    position: str
    location: str
    work_responsibility: str
    required_skills: list[str]
    option_skills: list[str]
    degree: str
    minimum_experience: int | None = Field(default=None, description="Minimum years of experience required")
