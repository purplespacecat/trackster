"""Pydantic schemas for Summary-related API requests and responses."""

from pydantic import BaseModel
from datetime import datetime


class SummaryData(BaseModel):
    """Schema for summary data."""
    id: int
    text: str
    note_count: int
    timestamp: str


class SummaryResponse(BaseModel):
    """Schema for summary response."""
    success: bool
    summary: SummaryData | None = None
    message: str | None = None


class SummaryCreateResponse(BaseModel):
    """Schema for summary creation response."""
    success: bool
    summary: SummaryData
