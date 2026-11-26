from sqlalchemy.orm import Session
from app.models.job import Job
from app.schemas.job import JobCreate
from app.schemas.job import JobUpdate

def create_job(db:Session, job:JobCreate):
     db_job=Job(
          title=job.title,
          company=job.company,
          location=job.location,
          description=job.description,
          salary=job.salary,
          required_skills=job.required_skills,
          experience_required=job.experience_required
     )
     db.add(db_job)
     db.commit()
     db.refresh(db_job)

     return db_job
def get_all_jobs(db:Session):
     return db.query(Job).all()
def get_job_by_id(db:Session,job_id:int):
     return db.query(Job).filter(
          Job.id==job_id
     ).first()
def update_job(db:Session,job_id:int,job_data:JobUpdate):

     job=db.query(Job).filter(
          Job.id==job_id
     ).first()

     if not job:
          return None

     update_data=job_data.model_dump(exclude_unset=True)

     for key,value in update_data.items():
          setattr(job,key,value)
     db.commit()
     db.refresh(job)

     return job
def delete_job(db:Session,job_id:int):
     job=db.query(Job).filter(
          Job.id==job_id
     ).first()
     if not job:
          return None
     
     db.delete(job)
     db.commit()

     return job