#The Experience class: ONE job
from pydantic import BaseModel, Field

class Experience(BaseModel): 
    company: str
    designation: str
    start_date: str
    end_date: str
    duration: str
    responsibilities: list[str] | None = None
