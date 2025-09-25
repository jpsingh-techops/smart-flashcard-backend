from pydantic import BaseModel

class FlashcardCreate(BaseModel):
    student_id: str
    question: str
    answer: str

class FlashcardResponse(BaseModel):
    question: str
    answer: str
    subject: str

    class Config:
        orm_mode = True
