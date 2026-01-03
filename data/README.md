# Data Directory

This directory contains application runtime data.

## Contents

- **notes.db**: SQLite database file (created automatically on first run)
  - Contains `notes` and `summaries` tables
  - Path configured in `.env` as `DATABASE_URL`

## Database Schema

### Notes Table
- `id`: Primary key
- `content`: Note text content
- `timestamp`: Creation timestamp

### Summaries Table
- `id`: Primary key
- `content`: AI-generated summary text
- `timestamp`: Creation timestamp

## Migrations

Database migrations are managed using Alembic. See `/alembic/` directory for migration scripts.

## Backup

To backup your data:
```bash
cp data/notes.db data/notes.db.backup
```

## Notes

- This directory is included in `.gitignore` to prevent committing database files
- Database files are excluded from Docker builds via `.dockerignore`
