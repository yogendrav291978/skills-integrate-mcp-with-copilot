"""
Database configuration and setup for the Mergington High School Activities API.
Uses SQLAlchemy ORM with SQLite for data persistence.
Can be easily migrated to PostgreSQL by changing the DATABASE_URL.
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database URL - SQLite for development, easily changeable to PostgreSQL
# Example PostgreSQL URL: "postgresql://user:password@localhost/mergington"
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./mergington_activities.db")

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dependency to get database session for FastAPI endpoints."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database by creating all tables."""
    Base.metadata.create_all(bind=engine)
