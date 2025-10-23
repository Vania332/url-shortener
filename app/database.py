from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from contextlib import contextmanager

SQLALCHEMY_DATABASE_URL = "sqlite:///./shortener.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False} # нужно только для SQLite 
)

SessionLocale = sessionmaker(autocommit=False,autoflush=False,bind=engine)

class Base(DeclarativeBase): pass

@contextmanager
def get_db():
    db = SessionLocale()
    try:
        yield db
    finally:
        db.close()