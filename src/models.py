"""
SQLAlchemy ORM models for the Mergington High School Activities API.
Defines the database schema for Activities and their participants.
"""

from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

# Association table for many-to-many relationship between Activities and Students
activity_participants = Table(
    'activity_participants',
    Base.metadata,
    Column('activity_id', String, ForeignKey('activities.name'), primary_key=True),
    Column('student_email', String, ForeignKey('students.email'), primary_key=True)
)


class Activity(Base):
    """Represents an extracurricular activity."""
    __tablename__ = "activities"

    name = Column(String, primary_key=True, index=True)
    description = Column(String)
    schedule = Column(String)
    max_participants = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationship to participants
    participants = relationship(
        "Student",
        secondary=activity_participants,
        back_populates="activities"
    )

    def to_dict(self):
        """Convert Activity to dictionary for API responses."""
        return {
            "name": self.name,
            "description": self.description,
            "schedule": self.schedule,
            "max_participants": self.max_participants,
            "participants": [p.email for p in self.participants],
        }


class Student(Base):
    """Represents a student who can register for activities."""
    __tablename__ = "students"

    email = Column(String, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationship to activities
    activities = relationship(
        "Activity",
        secondary=activity_participants,
        back_populates="participants"
    )
