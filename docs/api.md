# API Documentation

Trackster Backend REST API reference.

## Base URL

```
http://localhost:8000
```

## Endpoints

### Health Check

#### GET /hello

Test endpoint to verify API is running.

**Response:**
```json
{
  "message": "Hello World"
}
```

---

### Notes

#### POST /note

Create a new note.

**Request Body:**
```json
{
  "content": "Your note content here"
}
```

**Response:**
```json
{
  "id": 1,
  "content": "Your note content here",
  "timestamp": "2025-01-03T12:00:00"
}
```

**Status Codes:**
- 200: Note created successfully
- 400: Invalid request

---

#### GET /notes

Retrieve all notes.

**Response:**
```json
{
  "notes": [
    {
      "id": 1,
      "content": "Note 1",
      "timestamp": "2025-01-03T12:00:00"
    },
    {
      "id": 2,
      "content": "Note 2",
      "timestamp": "2025-01-03T12:30:00"
    }
  ],
  "count": 2
}
```

**Status Codes:**
- 200: Success
- 500: Server error

---

#### DELETE /note/{note_id}

Delete a specific note.

**Path Parameters:**
- `note_id` (integer): ID of the note to delete

**Response:**
```json
{
  "message": "Note deleted successfully"
}
```

**Status Codes:**
- 200: Note deleted successfully
- 404: Note not found
- 500: Server error

---

### AI Summaries

#### POST /notes/summary

Generate an AI-powered summary of all notes.

**Response:**
```json
{
  "summary": "AI-generated summary of all your notes...",
  "timestamp": "2025-01-03T13:00:00"
}
```

**Status Codes:**
- 200: Summary generated successfully
- 500: Server or AI service error

**Notes:**
- Requires valid `GEMINI_API_KEY` in environment
- Processes all notes in the database
- May take several seconds depending on note count

---

#### GET /notes/summary/latest

Retrieve the most recent AI-generated summary.

**Response:**
```json
{
  "summary": "Latest AI summary...",
  "timestamp": "2025-01-03T13:00:00"
}
```

**Status Codes:**
- 200: Success
- 404: No summaries found
- 500: Server error

---

## Error Handling

All endpoints return errors in the following format:

```json
{
  "detail": "Error message description"
}
```

## Interactive Documentation

FastAPI provides automatic interactive documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Authentication

Currently, the API does not require authentication. This should be added for production use.

## Rate Limiting

No rate limiting is currently implemented. Consider adding rate limiting for production deployments.

## CORS

CORS is configured to allow requests from the frontend. Update CORS settings in `main.py` for production.
