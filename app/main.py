from fastapi import FastAPI
from app.database.connection import engine, Base
from app.models.candidate import Candidate
from app.routers import candidate_router

from app.models.job import Job
from app.routers import job_router

app = FastAPI(
    title="Job Portal API",
    description="Backend API for managing jobs and applications",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {
        "message": "Welcome to Job Portal API"
    }

app.include_router(candidate_router.router)
app.include_router(job_router.router)