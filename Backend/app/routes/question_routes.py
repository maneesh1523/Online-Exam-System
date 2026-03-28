from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.question import Question
from app.schemas.question_schema import QuestionCreate

from app.dependencies import get_current_user
from app.dependencies import require_admin   # 🔥 IMPORTANT

router = APIRouter()

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ CREATE QUESTION (ADMIN ONLY)
@router.post("/questions")
def create_question(
    question: QuestionCreate,
    db: Session = Depends(get_db),
    admin: dict = Depends(require_admin)
):
    new_question = Question(**question.dict())

    db.add(new_question)
    db.commit()
    db.refresh(new_question)

    return {"message": "Question added successfully"}


# ✅ GET ALL QUESTIONS
@router.get("/questions")
def get_questions(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return db.query(Question).all()


# ✅ GET QUESTIONS BY SUBJECT
@router.get("/questions/{subject_id}")
def get_questions_by_subject(
    subject_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    questions = db.query(Question).filter(Question.subject_id == subject_id).all()

    return questions