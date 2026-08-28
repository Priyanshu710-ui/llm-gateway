# LLM Gateway

A production-oriented LLM Gateway built with FastAPI, Redis, provider routing/fallback, rate limiting, budget tracking, and Prometheus/Grafana observability.

## Local architecture

Client → FastAPI Gateway → Redis (rate/budget) → Provider Router → Ollama / Llama 3.2 → Response

## Features

- OpenAI-style `POST /v1/chat/completions`
- Provider routing and fallback
- Per-team rate limiting with Redis
- Per-team daily budget tracking
- Prometheus metrics
- Grafana provisioning
- Health and API documentation endpoints
- Docker Compose setup for local development

## Run locally

```bash
docker compose up --build
```

Or run the API directly:

```bash
uvicorn app.main:app --reload
```

## Endpoints

- `GET /health`
- `GET /metrics`
- `POST /v1/chat/completions`
- `GET /docs`

## Example

```json
{
  "model": "llama3.2",
  "messages": [
    {"role": "user", "content": "Explain what an LLM Gateway is."}
  ],
  "max_tokens": 150,
  "temperature": 0.3,
  "provider_order": ["ollama"]
}
```

## Deployment note

The local Docker stack includes Redis, Ollama, Prometheus, and Grafana. A Vercel deployment can host the FastAPI application, but local-only dependencies such as `localhost:6379` Redis and `localhost:11434` Ollama must be replaced with reachable hosted services for a fully remote deployment.
