from sqlalchemy.orm import Session
from app.models.candidate import Candidate
from app.schemas.candidate import CandidateCreate
from sqlalchemy import cast, String

def create_candidate(db:Session,candidate:CandidateCreate):

     db_candidate=Candidate(
          name=candidate.name,
          email=candidate.email,
          skills=candidate.skills,
          experience=candidate.experience
     )

     db.add(db_candidate)
     db.commit()
     db.refresh(db_candidate)

     return db_candidate
def get_all_candidates(db: Session):
    return db.query(Candidate).all()
def update_candidate(db:Session,name:str,experience:int):
     candidate = db.query(Candidate).filter(
    Candidate.name.ilike(name.strip())
).first()

     if candidate:
          candidate.experience=experience
          db.commit()
          db.refresh(candidate)

          return candidate
     return None
def delete_candidate(db:Session, name:str):
     candidate=db.query(Candidate).filter(
          Candidate.name.ilike(name.strip())
     ).first()

     if candidate:
          db.delete(candidate)
          db.commit()
          return candidate
     return None
def get_candidate_by_id(db:Session,candidate_id:int):
     return db.query(Candidate).filter(
          Candidate.id==candidate_id    
     ).first()
def search_candidates_by_skill(db: Session, skill: str):
    return db.query(Candidate).filter(
        cast(Candidate.skills, String).like(f'%"{skill}"%')
    ).all()
def filter_candidates_by_experience(db:Session,min_experience:int):
     return db.query(Candidate).filter(
          Candidate.experience>=min_experience
     ).all()