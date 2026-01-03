"""Backend package for Trackster application."""

from .api import notes_router, summaries_router
from .models import Base, NoteDB, SummaryDB, get_db
from .services import generate_notes_summary
from .schemas import (
    NoteCreate,
    NoteResponse,
    NoteCreateResponse,
    NoteListResponse,
    NoteDeleteResponse,
    SummaryData,
    SummaryResponse,
    SummaryCreateResponse,
)

__all__ = [
    "notes_router",
    "summaries_router",
    "Base",
    "NoteDB",
    "SummaryDB",
    "get_db",
    "generate_notes_summary",
    "NoteCreate",
    "NoteResponse",
    "NoteCreateResponse",
    "NoteListResponse",
    "NoteDeleteResponse",
    "SummaryData",
    "SummaryResponse",
    "SummaryCreateResponse",
]
