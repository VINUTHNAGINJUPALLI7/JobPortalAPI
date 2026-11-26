from pydantic import BaseModel,Field
from typing import Optional

class JobCreate(BaseModel):
     title:str
     company:str
     location:str
     description:str
     salary:int=Field(gt=0)
     required_skills:list[str]
     experience_required:int=Field(ge=0)
     
class JobUpdate(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None
    salary: Optional[int] = Field(default=None, gt=0)
    required_skills: Optional[list[str]] = None
    experience_required: Optional[int] = Field(default=None, ge=0)