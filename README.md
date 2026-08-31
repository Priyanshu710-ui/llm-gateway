<div align="center">

# ⚡ LLM GATEWAY

### **One API. Every Model. Zero Provider Lock-In.**

**Route • Fallback • Rate Limit • Budget • Observe**

<p>
  <a href="https://github.com/Priyanshu710-ui/llm-gateway"><img src="https://img.shields.io/badge/Repository-GitHub-181717?style=for-the-badge&logo=github" alt="GitHub Repository"></a>
  <a href="https://llm-gateway-nine.vercel.app"><img src="https://img.shields.io/badge/Live-Demo-000000?style=for-the-badge&logo=vercel" alt="Live Demo"></a>
  <a href="https://llm-gateway-nine.vercel.app/docs"><img src="https://img.shields.io/badge/API-Swagger-85EA2D?style=for-the-badge&logo=swagger&logoColor=black" alt="Swagger API"></a>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white" alt="Redis">
  <img src="https://img.shields.io/badge/Ollama-000000?style=for-the-badge" alt="Ollama">
  <img src="https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white" alt="Prometheus">
  <img src="https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white" alt="Grafana">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
</p>

</div>

---

## 🧠 The Idea

Your application should not have to care **which LLM provider is alive, cheapest, or available**.

That is the gateway's job.

```text
                    YOUR APPLICATION
                           │
                           ▼
                ┌─────────────────────┐
                │     LLM GATEWAY     │
                │                     │
                │  🔀 Smart Routing   │
                │  🔄 Fallback Chain  │
                │  ⚡ Rate Limiting   │
                │  💰 Budget Guard    │
                │  📊 Observability   │
                └──────────┬──────────┘
                           │
            ┌──────────────┼──────────────┐
            ▼              ▼              ▼
        ┌────────┐     ┌──────────┐    ┌────────┐
        │ OpenAI │     │Anthropic │    │ Ollama │
        └────────┘     └──────────┘    └────────┘
                           │
                           ▼
                    🚀 LLM RESPONSE
```

> **One integration for your app. Multiple providers behind the scenes.**

---

## 🚀 Live Demo

### [⚡ Launch LLM Gateway](https://llm-gateway-nine.vercel.app)

### [📚 Open Interactive API Docs](https://llm-gateway-nine.vercel.app/docs)

> **Heads-up:** the hosted demo showcases the FastAPI application. The full local infrastructure stack includes **Redis + Ollama + Prometheus + Grafana** through Docker Compose.

---

## 🔥 Why This Project Exists

Building an AI application is easy.

Building the **infrastructure around AI** is where things get interesting.

Real applications need to answer questions like:

- What happens when a model provider goes down?
- How do we prevent one team from flooding the API?
- How do we stop runaway LLM spending?
- How do we know which provider is slow or failing?
- How can developers switch providers without rewriting their app?

**LLM Gateway is built around those problems.**

---

## ✨ Core Features

| Capability | What it does |
|---|---|
| 🔀 **Provider Routing** | Send requests through a configurable provider order |
| 🔄 **Automatic Fallback** | Try the next provider when the current provider fails |
| ⚡ **Per-Team Rate Limits** | Redis-backed request limiting per team |
| 💰 **Daily Budget Guard** | Reject requests when a team's estimated daily budget is exhausted |
| 🪙 **Local Zero-Cost Mode** | Use Ollama for development without paid API calls |
| 📊 **Prometheus Metrics** | Measure traffic, latency, tokens, failures and rejections |
| 📈 **Grafana Monitoring** | Visualize gateway health and usage |
| ❤️ **Health Checks** | Check service and Redis availability |
| 📚 **Swagger UI** | Explore and test the API interactively |
| 🐳 **Docker Compose** | Spin up the complete local stack with one command |

---

## 🏗️ Architecture

```text
                           ┌───────────────────────┐
                           │       CLIENT APP      │
                           │  Web / Mobile / Agent │
                           └────────────┬──────────┘
                                        │
                                        ▼
                       ┌─────────────────────────────┐
                       │        FASTAPI GATEWAY      │
                       │                             │
                       │  Request Validation         │
                       │  Provider Routing            │
                       │  Fallback Handling           │
                       │  Rate Limiting               │
                       │  Budget Enforcement          │
                       │  Metrics / Telemetry         │
                       └───────────┬─────────┬───────┘
                                   │         │
                    ┌──────────────┘         └───────────────┐
                    ▼                                        ▼
              ┌───────────┐                         ┌─────────────────┐
              │   REDIS   │                         │ LLM PROVIDERS   │
              │           │                         │                 │
              │ Limits    │                         │ • OpenAI        │
              │ Budgets   │                         │ • Anthropic     │
              │ Counters  │                         │ • Ollama        │
              └───────────┘                         └───────┬─────────┘
                                                            │
                                                            ▼
                                                   ┌──────────────────┐
                                                   │   LLM RESPONSE   │
                                                   └────────┬─────────┘
                                                            │
                                                            ▼
                                                   ┌──────────────────┐
                                                   │ PROMETHEUS +     │
                                                   │     GRAFANA      │
                                                   └──────────────────┘
```

---

## ⚡ Quick Start

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Priyanshu710-ui/llm-gateway.git
cd llm-gateway
```

### 2️⃣ Create your environment file

**Windows**

```powershell
copy .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

For a local, zero-cost setup:

```env
DEFAULT_PROVIDER_ORDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
OTEL_SDK_DISABLED=true
```

### 3️⃣ Pull a local model

```bash
ollama pull llama3.2
```

Make sure Ollama is running.

### 4️⃣ Start the stack 🚀

```bash
docker compose up --build
```

### 5️⃣ Open the services

| Service | URL |
|---|---|
| 🚀 Gateway | http://localhost:8000 |
| 📚 Swagger | http://localhost:8000/docs |
| ❤️ Health | http://localhost:8000/health |
| 📊 Metrics | http://localhost:8000/metrics |
| 🔥 Prometheus | http://localhost:9090 |
| 📈 Grafana | http://localhost:3000 |

---

## 📡 API Usage

### `POST /v1/chat/completions`

The gateway exposes a provider-agnostic chat completion endpoint.

#### Required header

```text
X-Team-Id: team-priyanshu
```

#### Optional controls

```text
X-Rate-Limit-Per-Min: 60
X-Daily-Budget-Usd: 10
```

#### Example request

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

#### Example response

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

## 🧪 Demo the Reliability Features

### ⚡ 1. Rate Limiting

Set a tiny request limit:

```text
X-Rate-Limit-Per-Min: 2
```

Then fire multiple requests quickly for the same team:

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

### 🔄 2. Provider Fallback

Define a provider chain:

```json
{
  "provider_order": [
    "openai",
    "anthropic",
    "ollama"
  ]
}
```

When a provider fails, the gateway moves down the chain instead of immediately failing the client request.

**Result:** your application keeps the same API contract while the infrastructure handles provider failures.

### 💰 3. Budget Protection

Give a team a daily budget:

```text
X-Daily-Budget-Usd: 10
```

The gateway checks the budget before routing and records estimated spend after successful calls.

Local Ollama requests can operate at:

```text
estimated_cost_usd = 0
```

Perfect for development, testing, demos and experiments.

---

## 📊 Observability

Metrics are exposed through:

```http
GET /metrics
```

The gateway tracks useful operational signals such as:

```text
✓ Request volume
✓ Request latency
✓ Provider usage
✓ Success / failure counts
✓ Token usage
✓ Rate-limit rejections
✓ Budget rejections
```

Prometheus collects the metrics.
Grafana turns them into dashboards.

**Because “it seems slow” is not an observability strategy.** 😌

---

## ❤️ Health Check

```http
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
│   ├── main.py                    # FastAPI app + API routes
│   ├── config.py                  # Environment configuration
│   ├── models.py                  # Request / response models
│   ├── router.py                  # Provider routing + fallback
│   ├── rate_limiter.py            # Redis token-bucket limiting
│   ├── budget.py                  # Daily budget tracking
│   ├── telemetry.py               # Metrics / tracing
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
│   └── provisioning/              # Datasource + dashboard config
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

## 🛠️ Tech Stack

```text
🐍 Python 3.12
⚡ FastAPI
🧠 OpenAI / Anthropic / Ollama providers
🧰 Redis
📊 Prometheus
📈 Grafana
🐳 Docker + Docker Compose
☁️ Vercel
```

Each piece has a job:

| Technology | Role |
|---|---|
| **FastAPI** | High-performance API layer |
| **Redis** | Rate-limit and budget state |
| **Ollama** | Local model inference |
| **Prometheus** | Metrics collection |
| **Grafana** | Monitoring and dashboards |
| **Docker Compose** | Reproducible local infrastructure |
| **Vercel** | Hosted API deployment |

---

## 🔐 Security Notes

This project is designed as an infrastructure foundation. Before exposing it publicly in production:

- Keep provider API keys in environment variables or a secret manager.
- Never commit `.env` files or credentials.
- Add API-key, JWT, or OAuth authentication.
- Use managed Redis and hosted model providers for remote deployments.
- Add TLS, request validation, audit logging and stronger access controls.

---

## ☁️ Deployment

### Vercel

The project includes a Vercel-compatible FastAPI entry point.

For a fully remote production deployment, replace local infrastructure with reachable hosted services:

```text
localhost:6379   → Managed Redis
localhost:11434  → Hosted LLM provider
Prometheus       → Hosted metrics stack
Grafana          → Hosted dashboards
```

### Docker

For local development and demos, Docker Compose is the easiest way to reproduce the full infrastructure stack.

---

## 🧑‍💻 Run Without Docker

Create a virtual environment:

```bash
python -m venv .venv
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start Redis and Ollama separately, then:

```bash
uvicorn app.main:app --reload
```

---

## 🗺️ Roadmap

- [x] ⚡ FastAPI gateway
- [x] 🔀 Provider routing
- [x] 🔄 Automatic fallback
- [x] ⚡ Redis rate limiting
- [x] 💰 Budget tracking
- [x] 📊 Prometheus metrics
- [x] 📈 Grafana provisioning
- [x] 🪶 Ollama local inference
- [x] ☁️ Vercel-compatible entry point
- [ ] 🔐 API-key / JWT authentication
- [ ] 🌊 Streaming responses
- [ ] 🧠 Request caching
- [ ] ❤️ Provider health scoring
- [ ] 🌍 Fully hosted production architecture

---

## 🎯 What Makes It Interesting?

This is not just another **“call an LLM API”** project.

It demonstrates the infrastructure concepts that appear when AI systems move from a prototype toward production:

```text
                    AI APPLICATION
                          │
                          ▼
                  ┌──────────────┐
                  │ LLM GATEWAY   │
                  └──────┬───────┘
                         │
            ┌────────────┼────────────┐
            ▼            ▼            ▼
        RELIABILITY    CONTROL    OBSERVABILITY
            │            │            │
         Fallback     Limits       Metrics
                       Budget       Dashboards
```

**The model generates the answer. The gateway keeps the system under control.**

---

## 👨‍💻 Author

### Priyanshu

Built as an exploration of **LLM infrastructure, reliability, distributed controls and AI platform engineering**.

**GitHub:** [Priyanshu710-ui](https://github.com/Priyanshu710-ui)

**Project:** [LLM Gateway](https://github.com/Priyanshu710-ui/llm-gateway)

---

<div align="center">

## ⭐ Star the repo if you like the project!

### Built with

**FastAPI • Redis • Ollama • Prometheus • Grafana • Docker**

<br>

`One API → Multiple Providers → Better Reliability`

</div>
