import httpx

from app.config import settings
from app.models import ChatMessage
from app.providers.base import BaseProvider, ProviderError, ProviderResult

# Rough per-1K-token pricing in USD (input, output). Adjust to your actual contract.
PRICING = {
    "claude-sonnet-5": (0.003, 0.015),
    "claude-haiku-4-5-20251001": (0.0008, 0.004),
    "default": (0.003, 0.015),
}


class AnthropicProvider(BaseProvider):
    name = "anthropic"

    def __init__(self):
        self.api_key = settings.anthropic_api_key
        self.base_url = "https://api.anthropic.com/v1"

    async def chat(
        self,
        model: str,
        messages: list[ChatMessage],
        max_tokens: int,
        temperature: float,
    ) -> ProviderResult:
        if not self.api_key:
            raise ProviderError("ANTHROPIC_API_KEY is not configured")

        payload = {
            "model": model,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": [m.model_dump() for m in messages],
        }
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
        }

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                resp = await client.post(
                    f"{self.base_url}/messages", json=payload, headers=headers
                )
        except httpx.RequestError as e:
            raise ProviderError(f"Anthropic request failed: {e}") from e

        if resp.status_code >= 400:
            raise ProviderError(f"Anthropic error {resp.status_code}: {resp.text[:300]}")

        data = resp.json()
        content = "".join(
            block.get("text", "") for block in data.get("content", []) if block.get("type") == "text"
        )
        usage = data.get("usage", {})
        prompt_tokens = usage.get("input_tokens", 0)
        completion_tokens = usage.get("output_tokens", 0)

        in_price, out_price = PRICING.get(model, PRICING["default"])
        cost = (prompt_tokens / 1000) * in_price + (completion_tokens / 1000) * out_price

        return ProviderResult(
            content=content,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            estimated_cost_usd=round(cost, 6),
        )
