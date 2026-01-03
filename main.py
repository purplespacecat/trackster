"""Main FastAPI application entry point."""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from backend import notes_router, summaries_router
from config import settings

# Create FastAPI application
app = FastAPI(
    title="Trackster API",
    description="Personal note-taking API with AI-powered summaries",
    version="1.0.0",
    debug=settings.debug,
)


# Global exception handlers
@app.exception_handler(SQLAlchemyError)
async def sqlalchemy_exception_handler(request: Request, exc: SQLAlchemyError):
    """Handle SQLAlchemy database errors."""
    return JSONResponse(
        status_code=500,
        content={"success": False, "detail": "Database operation failed"}
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle all other unexpected exceptions."""
    return JSONResponse(
        status_code=500,
        content={"success": False, "detail": "An unexpected error occurred"}
    )


# Health check endpoint
@app.get("/hello", tags=["health"])
def health_check():
    """Health check endpoint."""
    return {"message": "Hello, from trackster!"}


# Include routers
app.include_router(notes_router)
app.include_router(summaries_router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug
    )
