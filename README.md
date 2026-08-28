<div align="center">

# 🚀 LLM Gateway

### One API. Multiple LLM Providers. Built-in Reliability.

**Route • Rate Limit • Budget • Fallback • Observe**

<p>
  <a href="https://github.com/Priyanshu710-ui/llm-gateway"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" alt="GitHub"></a>
  <a href="https://llm-gateway-nine.vercel.app"><img src="https://img.shields.io/badge/Live%20Demo-Vercel-000000?style=for-the-badge&logo=vercel" alt="Live Demo"></a>
  <a href="https://llm-gateway-nine.vercel.app/docs"><img src="https://img.shields.io/badge/API-Swagger%20Docs-85EA2D?style=for-the-badge&logo=swagger&logoColor=black" alt="Swagger Docs"></a>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" alt="Redis">
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge" alt="Ollama">
  <img src="https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white" alt="Prometheus">
  <img src="https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white" alt="Grafana">
</p>

</div>

---

## 🎯 What is an LLM Gateway?

**LLM Gateway** is a middleware layer between an application and Large Language Model providers.

Instead of building separate integrations for every provider, applications can send requests through one consistent API while the gateway handles routing, fallback, rate limiting, budget checks, and observability.

> **One endpoint in your app. Smarter infrastructure behind it.**

---

## 🌐 Live Demo

### 🚀 Production Deployment

**[Open the LLM Gateway](https://llm-gateway-nine.vercel.app)**

**[Open Swagger API Docs](https://llm-gateway-nine.vercel.app/docs)**

> **Note:** The hosted Vercel demo is a deployment showcase for the FastAPI application. The complete local stack uses Ollama, Redis, Prometheus, and Grafana through Docker Compose.

---

## 🧠 Architecture

```text
                         ┌─────────────────────┐
                         │     Client / App    │
                         └──────────┬──────────┘
                                    │
                                    ▼
                    ┌─────────────────────────────┐
                    │       FastAPI Gateway       │
                    │                             │
                    │  🔀 Provider Routing        │
                    │  🔄 Automatic Fallback      │
                    │  ⚡ Rate Limiting           │
                    │  💰 Budget Control          │
                    │  📊 Metrics + Telemetry     │
                    └───────────┬───────┬─────────┘
                                │       │
                     ┌──────────┘       └───────────────┐
                     ▼                                  ▼
              ┌─────────────┐                    ┌───────────────┐
              │    Redis    │                    │ LLM Providers │
              │             │                    │               │
              │ Rate Limit  │                    │   OpenAI      │
              │ Budget Data │                    │   Anthropic   │
              └─────────────┘                    │   Ollama      │
                                                 └───────┬───────┘
                                                         │
                                                         ▼
                                                ┌─────────────────┐
                                                │  LLM Response   │
                                                └────────┬────────┘
                                                         │
                                                         ▼
                                                ┌─────────────────┐
                                                │ Prometheus /    │
                                                │    Grafana      │
                                                └─────────────────┘
```

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔀 **Provider Routing** | Select providers in a configurable order |
| 🔄 **Automatic Fallback** | Move to the next provider when one fails |
| ⚡ **Per-Team Rate Limiting** | Redis-backed request limiting |
| 💰 **Daily Budget Control** | Track and enforce team spending limits |
| 🪙 **Zero-Cost Local Mode** | Run development requests through Ollama |
| 📊 **Prometheus Metrics** | Track requests, latency, tokens and rejections |
| 📈 **Grafana Dashboard** | Visualize gateway traffic and health |
| ❤️ **Health Checks** | Monitor gateway and Redis connectivity |
| 📚 **Swagger UI** | Interactive API testing with FastAPI docs |
| 🐳 **Docker Compose** | Run the complete local stack with one command |

---

## ⚡ Quick Start

### 1. Clone

```bash
git clone https://github.com/Priyanshu710-ui/llm-gateway.git
cd llm-gateway
```

### 2. Configure environment

Windows:

```powershell
copy .env.example .env
```

macOS / Linux:

```bash
cp .env.example .env
```

For local, zero-cost development:

```env
DEFAULT_PROVIDER_ORDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OTEL_SDK_DISABLED=true
```

### 3. Install Ollama model

```bash
ollama pull llama3.2
```

Make sure Ollama is running.

### 4. Start everything

```bash
docker compose up --build
```

### 5. Open the services

| Service | URL |
|---|---|
| 🚀 Gateway | http://localhost:8000 |
| 📚 Swagger | http://localhost:8000/docs |
| ❤️ Health | http://localhost:8000/health |
| 📊 Metrics | http://localhost:8000/metrics |
| 🔥 Prometheus | http://localhost:9090 |
| 📈 Grafana | http://localhost:3000 |

---

## 📡 API

### `POST /v1/chat/completions`

Required header:

```text
X-Team-Id: team-priyanshu
```

Optional headers:

```text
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
  "provider_order": ["ollama"]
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
  "fallback_chain": ["ollama"]
}
```

---

## ⚡ Rate Limiting Demo

Set:

```text
X-Rate-Limit-Per-Min: 2
```

Then send requests rapidly for the same team.

Expected behavior:

```text
Request 1  → 200 OK ✅
Request 2  → 200 OK ✅
Request 3  → 429 Too Many Requests 🚫
```

Example rejection:

```json
{
  "detail": "Rate limit exceeded for team 'team-priyanshu' (2/min)"
}
```

---

## 🔄 Provider Fallback

You can define an ordered provider chain:

```json
{
  "provider_order": [
    "openai",
    "anthropic",
    "ollama"
  ]
}
```

If a provider fails, the gateway attempts the next provider and reports the provider that ultimately served the request.

This provides resilience while keeping the client integration unchanged.

---

## 💰 Budget Control

Each team can have a configurable daily budget.

The gateway checks the budget before routing and records estimated spend after a successful request.

For local Ollama inference:

```text
estimated_cost_usd = 0
```

This makes the project easy to demonstrate without requiring paid LLM API calls.

---

## 📊 Observability

Prometheus metrics are available at:

```text
GET /metrics
```

Tracked metrics include:

- Total requests
- Request latency
- Provider usage
- Successful / failed requests
- Token usage
- Rate-limit rejections
- Budget rejections

Grafana is pre-provisioned for local visualization.

---

## 🩺 Health Check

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

## 🗂️ Project Structure

```text
llm-gateway/
│
├── app/
│   ├── main.py                    # FastAPI app + routes
│   ├── config.py                  # Environment configuration
│   ├── models.py                  # Request / response models
│   ├── router.py                  # Routing + fallback
│   ├── rate_limiter.py            # Redis token-bucket limiter
│   ├── budget.py                  # Daily budget tracking
│   ├── telemetry.py               # Prometheus / tracing
│   └── providers/
│       ├── base.py
│       ├── openai_provider.py
│       ├── anthropic_provider.py
│       └── ollama_provider.py
│
├── api/
│   └── index.py                   # Vercel entry point
│
├── grafana/
│   └── provisioning/              # Dashboard + datasource config
│
├── Dockerfile
├── docker-compose.yml
├── prometheus.yml
├── requirements.txt
├── requests.http
├── .env.example
├── vercel.json
└── README.md
```

---

## 🔐 Security

- Never commit `.env` or API keys.
- Use authentication before exposing the gateway publicly.
- Store provider keys only in environment variables / secret stores.
- Replace local Redis and Ollama endpoints with hosted services for production.

---

## ☁️ Deployment

### Vercel

The FastAPI application includes a Vercel entry point and configuration.

For a fully remote production setup, local dependencies must be replaced by reachable hosted services:

```text
localhost:6379   → Managed / hosted Redis
localhost:11434  → Hosted LLM provider
Prometheus       → Hosted monitoring
Grafana          → Hosted dashboarding
```

### Docker

The local Docker Compose stack is the recommended way to reproduce the complete development environment.

---

## 🧪 Development Without Docker

Create a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Then start Redis and Ollama separately and run:

```bash
uvicorn app.main:app --reload
```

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
- [x] Vercel-compatible entry point
- [ ] API-key / JWT authentication
- [ ] Streaming responses
- [ ] Request caching
- [ ] Provider health scoring
- [ ] Fully hosted production architecture

---

## 👨‍💻 Author

### Priyanshu

**GitHub:** [Priyanshu710-ui](https://github.com/Priyanshu710-ui)

**Project:** [LLM Gateway](https://github.com/Priyanshu710-ui/llm-gateway)

---

<div align="center">

### ⭐ Star the repository if you find it useful!

Built with **FastAPI • Redis • Ollama • Prometheus • Grafana**

</div>
