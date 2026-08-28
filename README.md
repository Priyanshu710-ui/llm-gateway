<<<<<<< HEAD
# LLM Gateway with Fallback Routing

A proxy that every LLM request runs through, with per-team rate limits,
daily budgets, and automatic provider failover (OpenAI → Anthropic → Ollama).

## Stack

- **Backend:** Python (FastAPI)
- **Rate limiting:** Redis token bucket
- **Observability:** OpenTelemetry (traces) + Prometheus (metrics)
- **Dashboards:** Grafana (pre-provisioned)
- **Providers:** OpenAI, Anthropic, Ollama

## Project layout

```
app/
  main.py            FastAPI app, endpoints, wiring
  config.py           Settings loaded from .env
  models.py            Request/response schemas
  rate_limiter.py       Redis token bucket
  budget.py              Per-team daily spend tracking
  telemetry.py             Prometheus metrics + OTel tracing setup
  router.py                 Fallback routing across providers
  providers/
    base.py                  Provider interface
    openai_provider.py
    anthropic_provider.py
    ollama_provider.py         Local, free, last-resort fallback
docker-compose.yml    Redis + gateway + Prometheus + Grafana
prometheus.yml         Scrape config
grafana/provisioning/   Auto-loaded datasource + dashboard
requests.http            Sample requests (VS Code REST Client)
.vscode/                  Run/debug config for VS Code
```

## Option A: Run everything with Docker (easiest)

```bash
cp .env.example .env
# edit .env and add your OPENAI_API_KEY / ANTHROPIC_API_KEY

docker compose up --build
```

- Gateway: http://localhost:8000
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000 (login `admin` / `admin`, dashboard "LLM Gateway Overview" is pre-loaded)

## Option B: Run locally in VS Code (for development)

1. Open this folder in VS Code.
2. Create a virtualenv and install deps:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Start Redis (needed for rate limiting/budgets):
   ```bash
   docker run -p 6379:6379 redis:7-alpine
   ```
4. Copy `.env.example` to `.env` and fill in your API keys.
5. Press **F5** in VS Code (uses `.vscode/launch.json`) — or run manually:
   ```bash
   uvicorn app.main:app --reload
   ```
6. Open `requests.http` and click "Send Request" above any block
   (requires the **REST Client** extension, already listed in
   `.vscode/extensions.json`).

## API

### `POST /v1/chat/completions`

Headers:
- `X-Team-Id` (required) — used for rate limiting and budget tracking
- `X-Rate-Limit-Per-Min` (optional, default from `.env`)
- `X-Daily-Budget-Usd` (optional, default from `.env`)

Body:
```json
{
  "model": "gpt-4o-mini",
  "messages": [{ "role": "user", "content": "hello" }],
  "max_tokens": 200,
  "temperature": 0.7,
  "provider_order": ["openai", "anthropic", "ollama"]
}
```

If the first provider errors out (timeout, 5xx, missing key), the gateway
automatically retries with the next provider in order and reports which
one ultimately served the request in `provider_used` and `fallback_chain`.

### `GET /metrics`
Prometheus-format metrics: request counts, latency histograms, fallback
events, rate-limit/budget rejections, and token usage — all labeled by
team, provider, and model.

### `GET /health`
Basic liveness + Redis connectivity check.

## Notes / things to adjust for production

- `PRICING` dicts in `providers/openai_provider.py` and
  `anthropic_provider.py` are rough estimates — update with your actual
  contracted rates.
- Add an auth layer (API key or JWT) in front of `/v1/chat/completions`
  before exposing this beyond localhost.
- The rate limiter and budget tracker are both per-`team_id`; extend the
  Redis key scheme if you need per-user or per-model limits too.
- Ollama requires a local model pulled (`ollama pull llama3`) and the
  Ollama server running for that fallback leg to actually succeed.
=======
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
>>>>>>> 541a603b5caea5ba478ecffc392fd28a31fc4c0a
