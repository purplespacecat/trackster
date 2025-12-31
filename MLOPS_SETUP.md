# Trackster MLOps Setup Guide

This guide covers the complete MLOps setup for Trackster, including LLM provider toggle, observability, and monitoring.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        Trackster Application                     │
│  ┌────────────┐    ┌──────────────────────────────────────┐    │
│  │  FastAPI   │───▶│      Provider Factory                 │    │
│  │   API      │    │  - Circuit Breaker                    │    │
│  └────────────┘    │  - Retry Logic                        │    │
│        │           │  - Automatic Fallback                 │    │
│        │           └──────────────────────────────────────┘    │
│        │                    │              │                    │
│        │           ┌────────▼───┐   ┌─────▼──────┐            │
│        │           │   Gemini   │   │   Ollama   │            │
│        │           │  Provider  │   │  Provider  │            │
│        │           └────────────┘   └────────────┘            │
│        │                                                        │
│        │           ┌─────────────────────────────┐            │
│        └──────────▶│  Observability Stack        │            │
│                    │  - Structured Logging       │            │
│                    │  - Prometheus Metrics       │            │
│                    │  - OpenTelemetry Traces     │            │
│                    └─────────────────────────────┘            │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
  ┌─────▼──────┐      ┌──────▼──────┐      ┌──────▼──────┐
  │ Prometheus │      │   Grafana   │      │   Jaeger    │
  │  (Metrics) │      │ (Dashboard) │      │  (Traces)   │
  └────────────┘      └─────────────┘      └─────────────┘
```

## Features

### 🔄 LLM Provider Toggle
- **Gemini**: Cloud-based (Google Gemini 2.5 Flash Lite)
- **Ollama**: Self-hosted (llama3.2)
- Environment variable-based switching
- Automatic fallback on failure

### 🛡️ Resilience Patterns
- **Circuit Breaker**: Prevents cascading failures
- **Retry Logic**: Exponential backoff (3 attempts)
- **Automatic Fallback**: Switches to backup provider
- **Health Checks**: Regular provider health monitoring

### 📊 Observability
- **Structured Logging**: JSON logs with context
- **Prometheus Metrics**: Request counts, latency, error rates
- **OpenTelemetry Tracing**: Distributed request tracing
- **Grafana Dashboards**: Pre-built LLM monitoring dashboard

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Edit `.env`:
```env
# Choose your LLM provider
LLM_PROVIDER=gemini  # or "ollama"

# Gemini API Key (required if using Gemini)
GEMINI_API_KEY=your_key_here

# Ollama Configuration (required if using Ollama)
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
```

### 3. Setup Ollama (if using Ollama provider)

Run the setup script:

```bash
./setup-ollama.sh
```

This will:
- Pull the Ollama Docker image
- Download the llama3.2 model
- Start Ollama on port 11434

### 4. Start the Full Stack

Using Docker Compose (recommended):

```bash
docker-compose up -d
```

This starts:
- **Ollama** (port 11434)
- **Trackster API** (port 8000)
- **Prometheus** (port 9090)
- **Grafana** (port 3001)
- **Jaeger UI** (port 16686)

Or run locally:

```bash
# Terminal 1: Start FastAPI
uvicorn main:app --reload

# Terminal 2: Start Reflex UI
reflex run
```

## Accessing Services

| Service | URL | Credentials |
|---------|-----|-------------|
| **Trackster API** | http://localhost:8000 | - |
| **API Docs (Swagger)** | http://localhost:8000/docs | - |
| **Prometheus** | http://localhost:9090 | - |
| **Grafana** | http://localhost:3001 | admin / admin |
| **Jaeger UI** | http://localhost:16686 | - |
| **Ollama** | http://localhost:11434 | - |
| **Reflex UI** | http://localhost:3000 | - |

## API Endpoints

### Health Checks

```bash
# Basic health check
curl http://localhost:8000/health

# Provider health check
curl http://localhost:8000/health/providers
```

### Metrics

```bash
# Prometheus metrics
curl http://localhost:8000/metrics
```

### Notes & Summaries

```bash
# Create note
curl -X POST http://localhost:8000/note \
  -H "Content-Type: application/json" \
  -d '{"text": "Test note"}'

# Generate summary (uses configured LLM provider)
curl -X POST http://localhost:8000/notes/summary?count=6
```

## Monitoring & Observability

### Prometheus Metrics

Available metrics:
- `llm_requests_total{provider, status}` - Total LLM requests
- `llm_inference_duration_seconds{provider}` - Inference latency histogram
- `llm_provider_health{provider}` - Provider health status (1=healthy, 0=unhealthy)
- `llm_circuit_breaker_state{provider}` - Circuit breaker state
- `llm_circuit_breaker_state_changes_total{provider, from_state, to_state}` - State transitions

### Grafana Dashboard

1. Open Grafana: http://localhost:3001
2. Login with `admin` / `admin`
3. Navigate to "Dashboards" → "Trackster LLM Monitoring"

The dashboard shows:
- Request rate and latency by provider
- Provider health status
- Circuit breaker activity
- Error rates

### Jaeger Tracing

1. Open Jaeger: http://localhost:16686
2. Select service: `trackster-api`
3. Click "Find Traces"

Traces show:
- End-to-end request flow
- LLM provider calls
- Circuit breaker events
- Fallback attempts

### Structured Logs

Logs are output in JSON format with context:

```json
{
  "event": "Generating summary",
  "level": "info",
  "provider": "ollama",
  "note_count": 6,
  "timestamp": "2025-12-31T15:30:00.123Z",
  "service": "trackster-api"
}
```

## Switching LLM Providers

### At Runtime (Environment Variable)

1. Edit `.env`:
   ```env
   LLM_PROVIDER=ollama  # Switch from gemini to ollama
   ```

2. Restart the application:
   ```bash
   docker-compose restart trackster-api
   # or
   # Ctrl+C and restart uvicorn
   ```

### Testing Fallback

The system automatically falls back to the alternate provider if the primary fails:

1. Set `LLM_PROVIDER=gemini`
2. Stop Ollama: `docker stop trackster-ollama`
3. If Gemini fails, it will try Ollama automatically
4. Check logs and Grafana to see fallback in action

## Circuit Breaker Configuration

Adjust in `.env`:

```env
# Open circuit after 5 consecutive failures
CIRCUIT_BREAKER_FAILURE_THRESHOLD=5

# Try to recover after 60 seconds
CIRCUIT_BREAKER_RECOVERY_TIMEOUT=60
```

## Troubleshooting

### Ollama Model Not Found

```bash
# Check available models
docker exec trackster-ollama ollama list

# Pull llama3.2 if missing
docker exec trackster-ollama ollama pull llama3.2
```

### Gemini API Errors

```bash
# Verify API key
grep GEMINI_API_KEY .env

# Test health endpoint
curl http://localhost:8000/health/providers
```

### Metrics Not Showing in Grafana

1. Check Prometheus targets: http://localhost:9090/targets
2. Verify `trackster-api` is UP
3. Check datasource in Grafana settings

### Traces Not Appearing in Jaeger

1. Verify Jaeger is running: http://localhost:16686
2. Check OTEL environment variables in `docker-compose.yml`
3. Look for connection errors in application logs

## MLOps Best Practices Demonstrated

### 1. **Configuration Management**
- Type-safe config with Pydantic Settings
- Environment-based configuration
- Validation at startup

### 2. **Resilience Patterns**
- Circuit breaker for fault isolation
- Retry with exponential backoff
- Graceful degradation with fallback

### 3. **Observability**
- Structured logging for searchability
- RED metrics (Rate, Errors, Duration)
- Distributed tracing for debugging

### 4. **Infrastructure as Code**
- Docker Compose for reproducibility
- Grafana provisioning
- Prometheus configuration

### 5. **Health Monitoring**
- Liveness checks (`/health`)
- Readiness checks (`/health/providers`)
- Dependency health tracking

## Next Steps

### Extend to Kubernetes

The current setup is ready for K8s deployment:

1. Convert Docker Compose to K8s manifests
2. Use Helm for packaging
3. Add Horizontal Pod Autoscaler based on metrics
4. Implement service mesh (Istio) for advanced traffic control

### Add More Providers

Easily extend with new providers:

```python
# llm_providers/openai_provider.py
class OpenAIProvider(BaseLLMProvider):
    def generate_summary(self, notes, count):
        # Implementation
        pass
```

### Advanced Monitoring

- Add Loki for log aggregation
- Set up Alertmanager for alerts
- Implement SLOs and error budgets
- Add LangSmith for LLM-specific observability

## Resources

- [Prometheus Query Examples](http://localhost:9090/graph)
- [Grafana Explore](http://localhost:3001/explore)
- [Jaeger Documentation](https://www.jaegertracing.io/docs/)
- [OpenTelemetry Python](https://opentelemetry.io/docs/instrumentation/python/)

## Support

For issues or questions:
1. Check application logs: `docker-compose logs trackster-api`
2. Review metrics in Grafana
3. Examine traces in Jaeger
4. Open an issue on GitHub
