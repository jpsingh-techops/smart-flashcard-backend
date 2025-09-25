from typing import Optional
from sqlmodel import SQLModel, Field

class Flashcard(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    student_id: str
    question: str
    answer: str
    subject: str
