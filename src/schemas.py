"""
Schema definitions for request/response validation using Pydantic.
Used by FastAPI for automatic request validation and OpenAPI documentation.
"""

from pydantic import BaseModel
from typing import List


class ActivityCreate(BaseModel):
    """Schema for creating a new activity."""
    name: str
    description: str
    schedule: str
    max_participants: int


class ActivityUpdate(BaseModel):
    """Schema for updating an existing activity."""
    description: str | None = None
    schedule: str | None = None
    max_participants: int | None = None


class ActivityResponse(BaseModel):
    """Schema for activity responses."""
    name: str
    description: str
    schedule: str
    max_participants: int
    participants: List[str] = []

    class Config:
        from_attributes = True


class StudentSignup(BaseModel):
    """Schema for student signup request."""
    email: str
