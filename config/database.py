from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

# Keep the database beside main.py even when started from another folder.
database_path = Path(__file__).resolve().parent.parent / "employees.db"
engine = create_engine(f"sqlite:///{database_path}", connect_args={"check_same_thread": False})


class Base(DeclarativeBase):
    """All database models share this collection of table definitions."""


def get_db():
    # FastAPI closes the session after each request, including failed requests.
    with Session(engine) as session:
        yield session
