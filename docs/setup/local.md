# Local Development Setup

This guide will help you set up the Trackster application for local development.

## Prerequisites

- Python 3.12 or higher
- pip (Python package manager)
- Git

## Installation Steps

### 1. Clone the Repository

```bash
git clone <repository-url>
cd trackster
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # For development/testing
```

### 4. Configure Environment

```bash
cp .env.example .env
# Edit .env and add your API keys
```

Required environment variables:
- `GEMINI_API_KEY`: Your Google Gemini API key

### 5. Initialize Database

```bash
# Run Alembic migrations
alembic upgrade head
```

### 6. Run the Application

You'll need two terminal windows:

**Terminal 1 - Backend:**
```bash
python main.py
# API will be available at http://localhost:8000
```

**Terminal 2 - Frontend:**
```bash
cd app_reflex
reflex run
# Frontend will be available at http://localhost:3000
```

## Development Workflow

### Running Tests

```bash
pytest
```

### Creating Database Migrations

```bash
alembic revision --autogenerate -m "description"
alembic upgrade head
```

### Code Quality

```bash
# Format code (if using black)
black .

# Lint code (if using flake8)
flake8 .
```

## Troubleshooting

### Database Issues

If you encounter database issues, you can reset it:
```bash
rm data/notes.db
alembic upgrade head
```

### Port Already in Use

If port 8000 or 3000 is already in use, you can change the ports in your `.env` file:
```
API_PORT=8001
```

## Next Steps

- See [Docker Setup](docker.md) for containerized deployment
- See [API Documentation](../api.md) for API endpoints
- See [AI Setup](ai_setup.md) for configuring AI features
