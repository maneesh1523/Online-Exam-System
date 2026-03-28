from pydantic import BaseModel

class ExamCreate(BaseModel):
    subject_id: int


class SubmitExam(BaseModel):
    answers: dict   # {question_id: selected_option}