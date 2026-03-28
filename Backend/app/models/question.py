from sqlalchemy import Column, Integer, String, ForeignKey
from app.database import Base

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(String(500), nullable=False)

    option1 = Column(String(200))
    option2 = Column(String(200))
    option3 = Column(String(200))
    option4 = Column(String(200))

    correct_answer = Column(String(200))

    subject_id = Column(Integer, ForeignKey("subjects.id"))