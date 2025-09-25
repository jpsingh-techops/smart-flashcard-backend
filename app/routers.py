from fastapi import APIRouter, Query, HTTPException
from sqlmodel import Session, select
from app.models import Flashcard
from app.schemas import FlashcardCreate, FlashcardResponse
from app.db import engine
import random

router = APIRouter()

# --------------------------
# Subject Classification Logic (Rule-Based)
# --------------------------
SUBJECT_KEYWORDS = {
    "Physics": ["force", "acceleration", "velocity", "newton", "motion", "gravity", "energy"],
    "Biology": ["cell", "photosynthesis", "organism", "dna", "evolution", "protein"],
    "Chemistry": ["atom", "molecule", "reaction", "compound", "bond", "acid", "base"],
    "Mathematics": ["algebra", "integral", "derivative", "theorem", "geometry", "equation"],
    "History": ["war", "revolution", "king", "empire", "treaty", "independence"],
    "Geography": ["river", "mountain", "continent", "climate", "ocean"],
}

def infer_subject(text: str) -> str:
    text_lower = text.lower()
    for subject, keywords in SUBJECT_KEYWORDS.items():
        if any(keyword in text_lower for keyword in keywords):
            return subject
    return "General Knowledge"  # default fallback


# --------------------------
# Routes
# --------------------------
@router.post("/flashcard")
def add_flashcard(flashcard: FlashcardCreate):
    subject = infer_subject(flashcard.question)

    flashcard_entry = Flashcard(
        student_id=flashcard.student_id,
        question=flashcard.question,
        answer=flashcard.answer,
        subject=subject
    )

    with Session(engine) as session:
        session.add(flashcard_entry)
        session.commit()
        session.refresh(flashcard_entry)

    return {
        "message": "Flashcard added successfully",
        "subject": subject
    }


@router.get("/get-subject", response_model=list[FlashcardResponse])
def get_flashcards(student_id: str = Query(...), limit: int = Query(5)):
    with Session(engine) as session:
        statement = select(Flashcard).where(Flashcard.student_id == student_id)
        results = session.exec(statement).all()

        if not results:
            raise HTTPException(status_code=404, detail="No flashcards found for this student")

        # Group by subject
        subject_groups = {}
        for card in results:
            subject_groups.setdefault(card.subject, []).append(card)

        # Shuffle within each subject group
        for cards in subject_groups.values():
            random.shuffle(cards)

        # Round-robin selection across subjects
        selected = []
        while len(selected) < limit and any(subject_groups.values()):
            for subject, cards in list(subject_groups.items()):
                if cards and len(selected) < limit:
                    selected.append(cards.pop())
                if not cards:
                    del subject_groups[subject]

        # Shuffle final selection
        random.shuffle(selected)

        return selected
