import logging
import time

import redis.asyncio as redis
from fastapi import FastAPI, Header, HTTPException, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest

from app.budget import BudgetTracker
from app.config import settings
from app.models import ChatCompletionRequest, ChatCompletionResponse
from app.rate_limiter import TokenBucketRateLimiter
from app.router import AllProvidersFailedError, route_chat_completion
from app.telemetry import (
    BUDGET_EXCEEDED_COUNT,
    RATE_LIMITED_COUNT,
    REQUEST_COUNT,
    REQUEST_LATENCY,
    TOKENS_USED,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("llm-gateway")


# ==========================================
# FASTAPI APP
# ==========================================

app = FastAPI(
    title="LLM Gateway",
    version="1.0.0",
)


# ==========================================
# REDIS
# ==========================================

redis_client: redis.Redis = redis.from_url(
    settings.redis_url,
    decode_responses=True
)

rate_limiter = TokenBucketRateLimiter(redis_client)
budget_tracker = BudgetTracker(redis_client)


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/health")
async def health():
    try:
        await redis_client.ping()
        redis_ok = True
    except Exception:
        redis_ok = False

    return {
        "status": "ok" if redis_ok else "degraded",
        "redis": redis_ok
    }


# ==========================================
# PROMETHEUS METRICS
# ==========================================

@app.get("/metrics")
async def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )


# ==========================================
# CHAT COMPLETIONS
# ==========================================

@app.post(
    "/v1/chat/completions",
    response_model=ChatCompletionResponse
)
async def chat_completions(
    req: ChatCompletionRequest,
    x_team_id: str = Header(..., alias="X-Team-Id"),
    x_rate_limit: int | None = Header(
        None,
        alias="X-Rate-Limit-Per-Min"
    ),
    x_daily_budget: float | None = Header(
        None,
        alias="X-Daily-Budget-Usd"
    ),
):

    # ==========================================
    # CONFIGURATION
    # ==========================================

    rate_limit = (
        x_rate_limit
        or settings.default_rate_limit_per_min
    )

    daily_budget = (
        x_daily_budget
        or settings.default_daily_budget_usd
    )


    # ==========================================
    # 1. RATE LIMIT CHECK
    # ==========================================

    allowed, tokens_left = await rate_limiter.allow(
        x_team_id,
        rate_limit
    )

    if not allowed:

        RATE_LIMITED_COUNT.labels(
            team_id=x_team_id
        ).inc()

        raise HTTPException(
            status_code=429,
            detail=(
                f"Rate limit exceeded for team "
                f"'{x_team_id}' ({rate_limit}/min)"
            ),
        )


    # ==========================================
    # 2. BUDGET CHECK
    # ==========================================

    has_budget = await budget_tracker.has_budget(
        x_team_id,
        daily_budget
    )

    if not has_budget:

        BUDGET_EXCEEDED_COUNT.labels(
            team_id=x_team_id
        ).inc()

        raise HTTPException(
            status_code=402,
            detail=(
                f"Daily budget of "
                f"${daily_budget:.2f} exceeded "
                f"for team '{x_team_id}'"
            ),
        )


    # ==========================================
    # 3. ROUTE REQUEST
    # ==========================================

    start = time.time()

    try:

        result = await route_chat_completion(
            req,
            settings.provider_order
        )

    except AllProvidersFailedError as e:

        REQUEST_COUNT.labels(
            team_id=x_team_id,
            provider="none",
            model=req.model,
            status="failed"
        ).inc()

        raise HTTPException(
            status_code=502,
            detail=(
                f"All providers failed "
                f"({e.chain}). "
                f"Last error: {e.last_error}"
            ),
        )


    # ==========================================
    # 4. METRICS
    # ==========================================

    elapsed = time.time() - start

    REQUEST_LATENCY.labels(
        provider=result.provider_used
    ).observe(elapsed)

    REQUEST_COUNT.labels(
        team_id=x_team_id,
        provider=result.provider_used,
        model=req.model,
        status="success"
    ).inc()


    TOKENS_USED.labels(
        team_id=x_team_id,
        provider=result.provider_used,
        kind="prompt"
    ).inc(
        result.prompt_tokens
    )


    TOKENS_USED.labels(
        team_id=x_team_id,
        provider=result.provider_used,
        kind="completion"
    ).inc(
        result.completion_tokens
    )


    # ==========================================
    # 5. RECORD SPEND
    # ==========================================

    if result.estimated_cost_usd > 0:

        await budget_tracker.record_spend(
            x_team_id,
            result.estimated_cost_usd
        )


    # ==========================================
    # RETURN RESPONSE
    # ==========================================

    return result


# ==========================================
# RUN SERVER
# ==========================================

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=True
    )