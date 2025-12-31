# Trackster

A personal note-taking journal application built with FastAPI backend and Reflex UI. Capture notes with timestamps, delete them easily, and manage your personal log in a clean, Python-only stack.

## Project Structure

```
trackster/
├── main.py              # FastAPI backend (REST API)
├── database.py          # SQLAlchemy database models
├── app_reflex/          # Reflex UI (frontend)
│   └── app_reflex.py    # Main Reflex application
├── rxconfig.py          # Reflex configuration
├── requirements.txt     # Python dependencies
└── README.md
```

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

You need to run **both** the backend and frontend:

### 1. Start the FastAPI backend (Terminal 1):
```bash
uvicorn main:app --reload
```
The API will be available at `http://localhost:8000`

### 2. Start the Reflex UI (Terminal 2):
```bash
reflex run
```
The UI will open automatically in your browser at `http://localhost:3000`

## Features

- **Note-taking** with automatic timestamps
- **AI-powered summaries** with multiple LLM providers:
  - **Google Gemini 2.5** (cloud-based)
  - **Ollama** (self-hosted, llama3.2)
  - Toggle between providers via environment variable
- **MLOps Observability Stack**:
  - Prometheus metrics for monitoring
  - Grafana dashboards for visualization
  - OpenTelemetry distributed tracing with Jaeger
  - Structured JSON logging
- **Resilience Patterns**:
  - Circuit breaker for fault isolation
  - Automatic retry with exponential backoff
  - Fallback to alternate provider on failure
- **Delete notes** with dedicated delete buttons next to each note
- **FastAPI backend** for robust REST API
- **Reflex UI** for modern, reactive interface (pure Python, no HTML/CSS/JS needed!)
- **Real-time updates** with refresh functionality
- **SQLite database** for persistent note storage
- **Clean, centered, minimal layout**

## API Endpoints

- `GET /hello` - Test endpoint returning a greeting
- `POST /note` - Add a new note with timestamp
  - Body: `{"text": "your note"}`
  - Returns: `{"received": "...", "timestamp": "...", "total_notes": N}`
- `GET /notes` - Retrieve all notes with timestamps and IDs
  - Returns: `{"notes": [{"id": 1, "text": "...", "timestamp": "..."}, ...]}`
- `DELETE /note/{note_id}` - Delete a note by ID
  - Returns: `{"success": true/false, "message": "..."}`
- `POST /notes/summary?count=6` - Generate AI summary of last N notes
  - Returns: `{"success": true, "summary": {...}}`
- `GET /notes/summary/latest` - Get most recent AI summary
  - Returns: `{"success": true, "summary": {...}}`

## API Documentation

Interactive API documentation is available at:
- **Swagger UI**: `http://localhost:8000/docs` (test endpoints directly)
- **ReDoc**: `http://localhost:8000/redoc` (alternative documentation view)

## Tech Stack

- **Backend**: FastAPI + Pydantic + SQLAlchemy
- **Frontend**: Reflex (Python-based reactive web framework)
- **Database**: SQLite
- **AI/LLM**:
  - Google Gemini 2.5 (gemini-2.5-flash-lite model)
  - Ollama (llama3.2, self-hosted)
- **Observability**:
  - Prometheus (metrics)
  - Grafana (dashboards)
  - Jaeger (distributed tracing)
  - Structlog (structured logging)
- **Resilience**: Circuit breaker (pybreaker) + Retry (tenacity)
- **Language**: Python 3.12+
- **Dependencies**: See `requirements.txt`

## MLOps Setup

For complete MLOps setup with monitoring, observability, and LLM provider toggle:

**📖 See [MLOPS_SETUP.md](MLOPS_SETUP.md) for detailed guide**

Quick start with full stack:
```bash
# Setup Ollama (optional, for self-hosted LLM)
./setup-ollama.sh

# Start all services (API + Monitoring)
docker-compose up -d

# Access services:
# - API: http://localhost:8000
# - Grafana: http://localhost:3001 (admin/admin)
# - Prometheus: http://localhost:9090
# - Jaeger: http://localhost:16686
```

## Docker Build & Push

To build and push the Docker image to Docker Hub:

```bash
./build-and-push.sh           # Push as spacecrab/trackster:latest
./build-and-push.sh v1.0.0    # Push with a specific version tag
```

The script automatically:
- Builds the Docker image with both backend and frontend
- Tags as `spacecrab/trackster:TAG` and `spacecrab/trackster:latest`
- Prompts for Docker Hub login if needed
- Pushes to Docker Hub

## Homelab Deployment

For deploying Trackster to a Kubernetes homelab environment:

- See **[Homelab Deployment Guide](../homelab/k8s/applications/trackster/README.md)**
- Quick start: Run `../homelab/k8s/applications/trackster/deploy.sh`
- Docker image: `spacecrab/trackster:latest` (includes both backend and frontend)
- Uses persistent storage for SQLite database
- Supports LoadBalancer and Ingress access

## AI Summary Setup

To enable the AI summary feature, you'll need a Google Gemini API key:

1. Get your API key at https://aistudio.google.com/apikey
2. Create a `.env` file in the project root
3. Add: `GEMINI_API_KEY=your_api_key_here`
4. Restart both servers

See `SETUP_AI_SUMMARY.md` for detailed instructions and troubleshooting.
