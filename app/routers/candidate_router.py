from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.candidate import CandidateCreate
from app.database.session import get_db
from app.models.candidate import Candidate

from app.services.candidate_service import (
    create_candidate,
    get_all_candidates,
    update_candidate,
    delete_candidate,
    get_candidate_by_id,
    search_candidates_by_skill,
    filter_candidates_by_experience
)

router = APIRouter()


# 1. Register Candidate
@router.post("/candidates/register")
def register_candidate(
    candidate: CandidateCreate,
    db: Session = Depends(get_db)
):
    return create_candidate(db, candidate)


# 2. Get All Candidates
@router.get("/candidates")
def get_candidates(db: Session = Depends(get_db)):
    return get_all_candidates(db)


# 3. Get Candidate By Name
@router.get("/candidates/name/{name}")
def get_candidate_by_name(
    name: str,
    db: Session = Depends(get_db)
):
    candidate = db.query(Candidate).filter(
        Candidate.name.ilike(name.strip())
    ).first()

    if candidate:
        return candidate

    return {"message": "Candidate not found"}


# 4. Update Candidate
@router.put("/candidates/{name}")
def update_candidate_api(
    name: str,
    experience: int,
    db: Session = Depends(get_db)
):
    candidate = update_candidate(db, name, experience)

    if candidate:
        return {
            "message": "Candidate updated successfully!",
            "candidate": candidate
        }

    return {"message": "Candidate not found."}

@router.delete("/candidates/{name}")
def delete_candidate_api(
    name: str,
    db: Session = Depends(get_db)
):
    candidate = delete_candidate(db, name)

    if candidate:
        return {
            "message": "Candidate deleted successfully!"
        }

    return {"message": "Candidate not found."}

@router.get("/candidates/id/{candidate_id}")
def get_candidate(
    candidate_id: int,
    db: Session = Depends(get_db)
):
    candidate = get_candidate_by_id(db, candidate_id)

    if candidate:
        return candidate

    return {"message": "Candidate not found"}

@router.get("/candidates/search")
def search_candidates(
    skill: str,
    db: Session = Depends(get_db)
):
    candidates = search_candidates_by_skill(db, skill)
    return candidates

@router.get("/candidates/experience")
def filter_candidates(
    min_experience: int,
    db: Session = Depends(get_db)
):
    return filter_candidates_by_experience(db, min_experience)
