from sqlmodel import SQLModel, create_engine
from sqlalchemy import text, create_engine as sa_create_engine
import psycopg2
import os

from app.models import Flashcard

# Configs
DB_USER = "postgres"
DB_PASS = "admin123"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "flashcard_db"

DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Create an engine for actual app DB
engine = create_engine(DATABASE_URL, echo=True)


def create_database_if_not_exists():
    """
    Connects to default 'postgres' DB and creates flashcard_db if not exists.
    """
    default_url = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/postgres"
    default_engine = sa_create_engine(default_url, isolation_level="AUTOCOMMIT")

    with default_engine.connect() as conn:
        # Check if DB exists
        result = conn.execute(
            text(f"SELECT 1 FROM pg_database WHERE datname='{DB_NAME}'")
        )
        exists = result.scalar()
        if not exists:
            conn.execute(text(f'CREATE DATABASE "{DB_NAME}"'))
            print(f"✅ Database {DB_NAME} created")
        else:
            print(f"ℹ️ Database {DB_NAME} already exists")


def init_db():
    create_database_if_not_exists()
    SQLModel.metadata.create_all(engine)
    print("✅ Tables created (if not present)")
