from sqlalchemy import Column,Integer,String,JSON
from app.database.connection import Base

class Job(Base):
     __tablename__ ="jobs"

     id=Column(Integer,primary_key=True,index=True)
     title=Column(String,nullable=False)
     company=Column(String,nullable=False)
     location=Column(String,nullable=False)
     description=Column(String,nullable=False)
     salary=Column(Integer,nullable=False)
     required_skills=Column(JSON,nullable=False)
     experience_required=Column(Integer,nullable=False)