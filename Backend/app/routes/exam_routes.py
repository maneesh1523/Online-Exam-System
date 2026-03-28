from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.exam import Exam
from app.models.question import Question

from app.schemas.exam_schema import ExamCreate, SubmitExam

from app.dependencies import get_current_user

router = APIRouter()


# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ START EXAM
@router.post("/start-exam")
def start_exam(
    exam: ExamCreate,
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    new_exam = Exam(
        user_id=user["user_id"],
        subject_id=exam.subject_id
    )

    db.add(new_exam)
    db.commit()
    db.refresh(new_exam)

    # Fetch questions
    questions = db.query(Question).filter(
        Question.subject_id == exam.subject_id
    ).all()

    return {
        "exam_id": new_exam.id,
        "questions": questions
    }


# ✅ SUBMIT EXAM
@router.post("/submit-exam/{exam_id}")
def submit_exam(
    exam_id: int,
    data: SubmitExam,
    db: Session = Depends(get_db),
    user: dict = Depends(get_current_user)
):
    exam = db.query(Exam).filter(Exam.id == exam_id).first()

    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")

    score = 0

    for q_id, answer in data.answers.items():
        question = db.query(Question).filter(Question.id == int(q_id)).first()

        if question and question.correct_answer == answer:
            score += 1

    exam.score = score
    db.commit()

    return {
        "message": "Exam submitted",
        "score": score
    }