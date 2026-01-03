"""Custom exceptions for the application."""


class TracksterException(Exception):
    """Base exception for Trackster application."""
    pass


class NoteNotFoundException(TracksterException):
    """Raised when a note is not found."""
    pass


class AIServiceException(TracksterException):
    """Raised when AI service encounters an error."""
    pass


class DatabaseException(TracksterException):
    """Raised when database operations fail."""
    pass
