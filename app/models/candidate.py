from sqlalchemy import Column,Integer,String,JSON
from app.database.connection import Base

class Candidate(Base):
     __tablename__ = "candidates"

     id=Column(Integer,primary_key=True,index=True)
     name=Column(String,nullable=False)
     email=Column(String,unique=True,nullable=False)
     skills=Column(JSON,nullable=False)
     experience=Column(Integer,nullable=False)