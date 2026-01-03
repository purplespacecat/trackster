"""API routes for note-related endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime

from backend.models import NoteDB, get_db
from backend.schemas import (
    NoteCreate,
    NoteCreateResponse,
    NoteListResponse,
    NoteResponse,
    NoteDeleteResponse,
)

router = APIRouter(prefix="/note", tags=["notes"])


@router.post("", response_model=NoteCreateResponse)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    """Create a new note."""
    db_note = NoteDB(text=note.text, timestamp=datetime.now())
    db.add(db_note)
    db.commit()
    db.refresh(db_note)

    total = db.query(NoteDB).count()

    return NoteCreateResponse(
        received=note.text,
        timestamp=db_note.timestamp.isoformat(),
        total_notes=total,
    )


@router.get("s", response_model=NoteListResponse)
def get_notes(db: Session = Depends(get_db)):
    """Get all notes."""
    db_notes = db.query(NoteDB).order_by(NoteDB.timestamp).all()
    notes = [
        NoteResponse(
            id=note.id,
            text=note.text,
            timestamp=note.timestamp
        )
        for note in db_notes
    ]
    return NoteListResponse(notes=notes)


@router.delete("/{note_id}", response_model=NoteDeleteResponse)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    """Delete a note by ID."""
    db_note = db.query(NoteDB).filter(NoteDB.id == note_id).first()
    if db_note:
        db.delete(db_note)
        db.commit()
        return NoteDeleteResponse(success=True, message="Note deleted")
    return NoteDeleteResponse(success=False, message="Note not found")
