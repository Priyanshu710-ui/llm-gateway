<div align="center">

# 🚀 LLM Gateway

### One API. Multiple LLM Providers. Built-in Reliability.

Route • Rate Limit • Budget • Fallback • Observe

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)](https://redis.io/)
[![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)](https://prometheus.io/)
[![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)](https://grafana.com/)
[![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge)](https://ollama.com/)

</div>

---

## 🧠 What is this?

**LLM Gateway** is a production-oriented middleware layer that gives applications one consistent API for working with Large Language Models.

Instead of wiring your application directly to a single provider, the gateway handles the boring-but-important stuff in one place:

- 🔀 Provider routing and fallback
- ⚡ Per-team rate limiting
- 💰 Daily budget tracking
- 📊 Request, latency, and token metrics
- ❤️ Health checks and API docs
- 🐳 Docker-based local infrastructure

The current local setup uses **Ollama + Llama 3.2** for zero-API-cost testing.

---

## 🏗️ Architecture

```text
┌─────────────────┐
│   Client / App  │
└────────┬────────┘
         │ OpenAI-style API
         ▼
┌─────────────────────────────┐
│        FastAPI Gateway      │
│                             │
│  🔒 Rate Limiter            │
│  💰 Budget Controller       │
│  🔀 Provider Router         │
│  📈 Metrics / Telemetry     │
└───────┬───────────┬─────────┘
        │           │
        ▼           ▼
   ┌────────┐   ┌──────────────┐
   │ Redis  │   │ LLM Providers│
   └────────┘   │              │
                │ OpenAI       │
                │ Anthropic    │
                │ Ollama       │
                └──────┬───────┘
                       │
                       ▼
                 🤖 LLM Response
                       │
                       ▼
               📊 Prometheus
                       │
                       ▼
                  📈 Grafana
```

---

## ✨ Key Features

| Feature | What it does |
|---|---|
| 🔀 **Provider Routing** | Chooses providers according to the requested order |
| 🔄 **Automatic Fallback** | Tries the next provider when one fails |
| ⚡ **Rate Limiting** | Enforces per-team request limits using Redis |
| 💰 **Budget Tracking** | Tracks daily spend per team |
| 🪙 **Local Zero-Cost Mode** | Run requests through Ollama without paid API calls |
| 📊 **Prometheus Metrics** | Exposes request, latency, token, and rejection metrics |
| 📈 **Grafana Dashboard** | Visualizes gateway health and traffic |
| ❤️ **Health Endpoint** | Checks service and Redis health |
| 📚 **Swagger UI** | Interactive API testing through `/docs` |
| 🐳 **Docker Compose** | Runs the gateway stack locally |

---

## 🗂️ Project Structure

```text
llm-gateway/
├── app/
│   ├── main.py                 # FastAPI application + API routes
│   ├── config.py               # Environment/config loading
│   ├── models.py               # Request/response schemas
│   ├── router.py               # Provider routing + fallback logic
│   ├── rate_limiter.py         # Redis token-bucket limiter
│   ├── budget.py               # Per-team daily budget tracking
│   ├── telemetry.py            # Prometheus metrics + tracing setup
│   └── providers/
│       ├── base.py
│       ├── openai_provider.py
│       ├── anthropic_provider.py
│       └── ollama_provider.py
├── grafana/
│   └── provisioning/           # Auto-provisioned Grafana dashboard
├── Dockerfile
├── docker-compose.yml
├── prometheus.yml
├── requests.http
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/Priyanshu710-ui/llm-gateway.git
cd llm-gateway
```

### 2. Configure environment

```bash
copy .env.example .env
```

On macOS/Linux:

```bash
cp .env.example .env
```

For the local zero-cost setup, keep Ollama enabled and use:

```env
DEFAULT_PROVIDER_ORDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OTEL_SDK_DISABLED=true
```

### 3. Install an Ollama model

```bash
ollama pull llama3.2
```

Make sure Ollama is running.

### 4. Start the stack

```bash
docker compose up --build
```

### 5. Open the services

| Service | URL |
|---|---|
| 🚀 Gateway | http://localhost:8000 |
| 📚 Swagger UI | http://localhost:8000/docs |
| ❤️ Health | http://localhost:8000/health |
| 📊 Metrics | http://localhost:8000/metrics |
| 🔥 Prometheus | http://localhost:9090 |
| 📈 Grafana | http://localhost:3000 |

---

## 🧪 API Example

### `POST /v1/chat/completions`

Headers:

```text
X-Team-Id: team-priyanshu
X-Rate-Limit-Per-Min: 60
X-Daily-Budget-Usd: 10
```

Request:

```json
{
  "model": "llama3.2",
  "messages": [
    {
      "role": "user",
      "content": "Explain what an LLM Gateway is in three sentences."
    }
  ],
  "max_tokens": 150,
  "temperature": 0.3,
  "provider_order": [
    "ollama"
  ]
}
```

Example response:

```json
{
  "provider_used": "ollama",
  "model": "llama3.2",
  "content": "An LLM Gateway is a middleware layer...",
  "prompt_tokens": 66,
  "completion_tokens": 103,
  "estimated_cost_usd": 0,
  "fallback_chain": [
    "ollama"
  ]
}
```

---

## ⚡ Rate Limiting Demo

The gateway supports a per-team rate limit using Redis.

For example:

```text
X-Rate-Limit-Per-Min: 2
```

Two requests can pass within the configured window. Additional requests are rejected with:

```text
429 Too Many Requests
```

Example:

```json
{
  "detail": "Rate limit exceeded for team 'team-priyanshu' (2/min)"
}
```

---

## 🔄 Provider Fallback

A request can specify an ordered provider chain:

```json
"provider_order": [
  "openai",
  "anthropic",
  "ollama"
]
```

If a provider fails, the router moves to the next available provider and returns the provider that ultimately served the request.

This makes the gateway more resilient than calling a single provider directly.

---

## 💰 Budget Control

Each team can have a daily spend limit.

The gateway checks the budget **before** routing a request and records the estimated spend after a successful response.

For local Ollama requests:

```text
estimated_cost_usd = 0
```

That makes Ollama a useful development and demonstration backend without requiring paid model APIs.

---

## 📊 Observability

Prometheus metrics are exposed at:

```text
GET /metrics
```

The gateway records metrics for areas such as:

- Total requests
- Request latency
- Successful / failed requests
- Provider usage
- Token usage
- Rate-limit rejections
- Budget rejections

Grafana is pre-provisioned for local dashboarding.

---

## ❤️ Health Check

```text
GET /health
```

Example:

```json
{
  "status": "ok",
  "redis": true
}
```

---

## 🛠️ Development Without Docker

Create a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start Redis separately, configure `.env`, then run:

```bash
uvicorn app.main:app --reload
```

---

## 🔐 Security Notes

- Never commit `.env` or API keys.
- Add authentication before exposing the gateway publicly.
- Treat provider API keys as secrets.
- For production, replace local Redis/Ollama endpoints with reachable managed services.
- Review provider pricing in the provider modules before using the budget tracker for real billing.

---

## ☁️ Vercel Deployment Note

The FastAPI application can be adapted for Vercel deployment, but the local Docker stack is **not** a drop-in hosted architecture.

The following local dependencies need hosted equivalents for a fully remote deployment:

```text
localhost:6379  → hosted Redis
localhost:11434  → hosted / remotely reachable LLM provider
Prometheus       → hosted monitoring solution
Grafana          → hosted dashboarding solution
```

The current Docker Compose setup is intentionally optimized for local development and demonstration.

---

## 🧭 Roadmap

- [x] FastAPI gateway
- [x] Provider routing
- [x] Automatic fallback
- [x] Redis rate limiting
- [x] Budget tracking
- [x] Prometheus metrics
- [x] Grafana provisioning
- [x] Ollama local inference
- [ ] API-key/JWT authentication
- [ ] Streaming responses
- [ ] Request caching
- [ ] Provider health scoring
- [ ] Hosted production deployment

---

## ⭐ Why this project?

Modern AI applications often depend on multiple model providers. That creates problems around reliability, cost, throttling, monitoring, and provider-specific integrations.

**LLM Gateway centralizes those concerns behind a single API.**

```text
One API
   ↓
Multiple Providers
   ↓
Safer Limits
   ↓
Controlled Costs
   ↓
Better Observability
   ↓
More Reliable AI Applications 🚀
```

---

## 👨‍💻 Author

**Priyanshu**

GitHub: https://github.com/Priyanshu710-ui

Repository: https://github.com/Priyanshu710-ui/llm-gateway

---

<div align="center">

### ⭐ Star the repository if you find it useful!

**Built with FastAPI • Redis • Ollama • Prometheus • Grafana**

</div>
