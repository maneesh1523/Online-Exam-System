from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.subject import Subject
from app.schemas.subject_schema import SubjectCreate
from app.dependencies import require_admin, get_current_user

router = APIRouter()

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ➕ CREATE SUBJECT (ADMIN ONLY)
@router.post("/subjects")
def create_subject(
    subject: SubjectCreate,
    db: Session = Depends(get_db),
    admin: dict = Depends(require_admin)
):
    existing = db.query(Subject).filter(Subject.name == subject.name).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Subject already exists")

    new_subject = Subject(name=subject.name)
    db.add(new_subject)
    db.commit()
    db.refresh(new_subject)

    return {"message": "Subject created successfully"}

# 📋 GET ALL SUBJECTS (ALL USERS)
@router.get("/subjects")
def get_subjects(
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    return db.query(Subject).all()