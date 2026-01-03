"""Pydantic schemas for Note-related API requests and responses."""

from pydantic import BaseModel, Field
from datetime import datetime


class NoteCreate(BaseModel):
    """Schema for creating a new note."""
    text: str = Field(..., min_length=1, description="Note text content")


class NoteResponse(BaseModel):
    """Schema for note response."""
    id: int
    text: str
    timestamp: datetime

    class Config:
        from_attributes = True


class NoteCreateResponse(BaseModel):
    """Schema for note creation response."""
    received: str
    timestamp: str
    total_notes: int


class NoteListResponse(BaseModel):
    """Schema for list of notes."""
    notes: list[NoteResponse]


class NoteDeleteResponse(BaseModel):
    """Schema for note deletion response."""
    success: bool
    message: str
