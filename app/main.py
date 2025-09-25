from fastapi import FastAPI
from app.routers import router
from app.db import init_db

app = FastAPI(title="Smart Flashcard System")

app.include_router(router)

@app.on_event("startup")
async def on_startup():
    init_db()
