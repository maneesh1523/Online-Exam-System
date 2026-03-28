# app/main.py
from fastapi import FastAPI

from app.models.user import User
from app.models.subject import Subject
from app.models.question import Question
from app.models.exam import Exam

from app.routes.user_routes import router as user_router   # Fixed import
from app.routes.subject_routes import router as subject_router
from app.routes.question_routes import router as question_router
from app.routes.exam_routes import router as exam_router

from app.database import engine, Base



app = FastAPI(title="Online Exam System API")

# Create tables
Base.metadata.create_all(bind=engine)

# Include router
app.include_router(user_router, prefix="/api")
app.include_router(subject_router, prefix="/api")
app.include_router(question_router, prefix="/api")
app.include_router(exam_router, prefix="/api")

@app.get("/")
def home():
    return {"message": "Online Exam System API Running"}