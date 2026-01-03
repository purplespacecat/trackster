"""API routes for AI summary-related endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from backend.models import NoteDB, SummaryDB, get_db
from backend.services import generate_notes_summary
from backend.schemas import SummaryData, SummaryCreateResponse, SummaryResponse

router = APIRouter(prefix="/notes/summary", tags=["summaries"])


@router.post("", response_model=SummaryCreateResponse)
def create_summary(count: int = 6, db: Session = Depends(get_db)):
    """Generate an AI summary of the last N notes."""
    db_notes = db.query(NoteDB).order_by(NoteDB.timestamp.desc()).limit(count).all()

    if not db_notes:
        return SummaryResponse(
            success=False,
            message="No notes available to summarize"
        )

    # Prepare notes for AI
    notes_for_ai = [
        {"text": note.text, "timestamp": note.timestamp.isoformat()}
        for note in reversed(db_notes)
    ]

    # Generate summary using AI
    summary_text = generate_notes_summary(notes_for_ai, count)

    # Save summary to database
    db_summary = SummaryDB(
        summary_text=summary_text,
        note_count=len(db_notes),
        timestamp=datetime.now()
    )
    db.add(db_summary)
    db.commit()
    db.refresh(db_summary)

    return SummaryCreateResponse(
        success=True,
        summary=SummaryData(
            id=db_summary.id,
            text=db_summary.summary_text,
            note_count=db_summary.note_count,
            timestamp=db_summary.timestamp.isoformat()
        )
    )


@router.get("/latest", response_model=SummaryResponse)
def get_latest_summary(db: Session = Depends(get_db)):
    """Get the most recent summary from the database."""
    db_summary = db.query(SummaryDB).order_by(SummaryDB.timestamp.desc()).first()

    if not db_summary:
        return SummaryResponse(
            success=False,
            message="No summaries generated yet"
        )

    return SummaryResponse(
        success=True,
        summary=SummaryData(
            id=db_summary.id,
            text=db_summary.summary_text,
            note_count=db_summary.note_count,
            timestamp=db_summary.timestamp.isoformat()
        )
    )
