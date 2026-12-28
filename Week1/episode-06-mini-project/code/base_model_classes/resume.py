# The Resume class: holds a list of Experience
from pydantic import BaseModel, Field
from base_model_classes.experience import Experience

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
