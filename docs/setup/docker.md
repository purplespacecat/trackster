# Docker Setup

This guide covers running Trackster using Docker.

## Prerequisites

- Docker installed and running
- Docker Hub account (for pulling/pushing images)

## Building the Docker Image

### Local Build

```bash
docker build -t trackster:latest .
```

### Multi-platform Build (for deployment)

```bash
# Build for linux/amd64 and linux/arm64
docker buildx build --platform linux/amd64,linux/arm64 -t trackster:latest .
```

## Running with Docker

### Using docker run

```bash
docker run -d \
  -p 8000:8000 \
  -p 3000:3000 \
  -e GEMINI_API_KEY=your_api_key_here \
  -v $(pwd)/data:/app/data \
  --name trackster \
  trackster:latest
```

### Using Docker Compose (Recommended)

Create a `docker-compose.yml` file:

```yaml
version: '3.8'

services:
  trackster:
    image: trackster:latest
    ports:
      - "8000:8000"
      - "3000:3000"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - DATABASE_URL=sqlite:///./data/notes.db
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

Then run:
```bash
docker-compose up -d
```

## Accessing the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

## Pushing to Docker Hub

The project includes a build script for pushing to Docker Hub:

```bash
./scripts/build-and-push.sh
```

This script:
1. Builds multi-platform images (amd64, arm64)
2. Pushes to Docker Hub
3. Tags with version and latest

## Volume Mounts

Important directories to mount:
- `/app/data`: SQLite database and data files

## Environment Variables

See `.env.example` for all available environment variables.

## Troubleshooting

### Container Logs

```bash
docker logs trackster
```

### Access Container Shell

```bash
docker exec -it trackster /bin/bash
```

### Rebuild Without Cache

```bash
docker build --no-cache -t trackster:latest .
```

## Production Considerations

- Use environment variables for secrets (don't commit `.env`)
- Set up persistent volumes for data
- Configure reverse proxy (nginx/traefik) for HTTPS
- Use Docker secrets or external secret management
- Monitor container health and logs
