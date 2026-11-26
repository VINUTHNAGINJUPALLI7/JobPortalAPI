from pydantic import BaseModel,EmailStr,Field

class CandidateCreate(BaseModel):
     name:str
     email:EmailStr
     skills:list[str]
     experience:int=Field(ge=0)
     