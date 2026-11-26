from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.job import JobCreate, JobUpdate

from app.services.job_service import (
    create_job,
    get_all_jobs,
    get_job_by_id,
    update_job,
    delete_job
)
router=APIRouter()

@router.post("/jobs")
def create_job_api(
     job:JobCreate,
     db:Session=Depends(get_db)
):
     return create_job(db,job)

@router.get("/jobs")
def get_jobs_api(db:Session=Depends(get_db)):
     return get_all_jobs(db)

@router.get("/jobs/{job_id}")
def get_job_api(
     job_id:int,
     db:Session=Depends(get_db)
):
     job=get_job_by_id(db,job_id)

     if job:
          return job
     return {"message":"Job not found"}

@router.put("/jobs/{job_id}")
def update_job_api(
     job_id:int,
     job_data:JobUpdate,
     db:Session=Depends(get_db)
):
     job=update_job(db,job_id,job_data)

     if job:
          return{
               "message":"Job updated successfully!",
               "job":job
          }
     return{
          "message":"Job not found"
     }
@router.delete("/jobs/{job_id}")
def delete_job_api(
     job_id:int,
     db:Session=Depends(get_db)
):
     job=delete_job(db,job_id)

     if job:
          return {
               "message":"Job deleted successfully!"
          }
     return{
          "message":"Job not found"
     }