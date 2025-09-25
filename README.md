Here’s the same **README.md** rewritten in a clean, professional format without emojis:

---

# Smart Flashcard System (FastAPI + PostgreSQL)

## Overview

The **Smart Flashcard System** is a backend service built with **FastAPI** and **PostgreSQL** that allows students to create and retrieve flashcards.

Unlike traditional flashcards, users do not specify the subject when creating a flashcard. Instead, the system automatically infers the subject (e.g., Biology, Physics, Chemistry, etc.) based on the flashcard content.

The API also supports fetching a mixed batch of flashcards across multiple subjects, intelligently shuffled for effective revision.

---

## Problem Statement

1. Students create flashcards by providing only:

   - `student_id`
   - `question`
   - `answer`

2. The system automatically detects the subject of the flashcard.
3. Students can retrieve flashcards by subject mix with a configurable `limit`.

---

## Features

- Automatic Subject Detection (Rule-based or ML-driven)
- Flashcard Storage in PostgreSQL
- Fetch Mixed Flashcards Across Subjects
- Student-specific Flashcard Retrieval
- RESTful API with FastAPI
- Database schema with SQLModel

---

## Project Structure

```
smart-flashcards/
│── app/
│   ├── __init__.py
│   ├── db.py          # Database connection and initialization
│   ├── main.py        # FastAPI entry point
│   ├── models.py      # SQLModel models (Flashcard)
│   ├── schemas.py     # Pydantic schemas for requests & responses
│   ├── routers.py     # API routes for flashcards
│   ├── utils.py       # Subject detection logic
│
│── requirements.txt   # Dependencies
│── README.md          # Project documentation
```

---

## Tech Stack

- **Backend Framework:** FastAPI
- **Database ORM:** SQLModel
- **Database:** PostgreSQL
- **Language:** Python 3.10+
- **Environment:** Virtualenv / Conda recommended

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/smart-flashcards.git
cd smart-flashcards
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Database

Update `DATABASE_URL` in `app/db.py`:

```python
DATABASE_URL = "postgresql://<username>:<password>@localhost:5432/flashcards"
```

Create the PostgreSQL database:

```sql
CREATE DATABASE flashcards;
```

### 5. Run Database Migration

```bash
python -m app.db
```

### 6. Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

Server will be available at:
[http://localhost:8000/docs](http://localhost:8000/docs) (Swagger UI)

---

## API Endpoints

### 1. Add Flashcard (with subject inference)

**POST** `/flashcard`

**Request:**

```json
{
  "student_id": "stu001",
  "question": "What is Newton's Second Law?",
  "answer": "Force equals mass times acceleration"
}
```

**Response:**

```json
{
  "message": "Flashcard added successfully",
  "subject": "Physics"
}
```

---

### 2. Get Flashcards by Mixed Subjects

**GET** `/get-subject?student_id=stu001&limit=5`

**Response:**

```json
[
  {
    "question": "What is Newton's Second Law?",
    "answer": "Force equals mass times acceleration",
    "subject": "Physics"
  },
  {
    "question": "What is photosynthesis?",
    "answer": "A process used by plants to convert light into energy",
    "subject": "Biology"
  }
]
```

---

## Subject Detection Logic

You can implement subject detection in two ways:

1. **Rule-based Classification** (default)
   Example:

   - "photosynthesis" → Biology
   - "gravity" → Physics
   - "atom" → Chemistry

2. **ML Model-based Classification**

   - Use a pre-trained NLP model (e.g., HuggingFace Transformers)
   - Train your own subject classifier on educational datasets

The default implementation uses rule-based detection for simplicity.

---
