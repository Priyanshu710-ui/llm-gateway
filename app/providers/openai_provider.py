import httpx

from app.config import settings
from app.models import ChatMessage
from app.providers.base import BaseProvider, ProviderError, ProviderResult

# Rough per-1K-token pricing in USD (input, output). Adjust to your actual contract.
PRICING = {
    "gpt-4o": (0.005, 0.015),
    "gpt-4o-mini": (0.00015, 0.0006),
    "default": (0.001, 0.002),
}


class OpenAIProvider(BaseProvider):
    name = "openai"

    def __init__(self):
        self.api_key = settings.openai_api_key
        self.base_url = "https://api.openai.com/v1"

    async def chat(
        self,
        model: str,
        messages: list[ChatMessage],
        max_tokens: int,
        temperature: float,
    ) -> ProviderResult:
        if not self.api_key:
            raise ProviderError("OPENAI_API_KEY is not configured")

        payload = {
            "model": model,
            "messages": [m.model_dump() for m in messages],
            "max_tokens": max_tokens,
            "temperature": temperature,
        }
        headers = {"Authorization": f"Bearer {self.api_key}"}

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                resp = await client.post(
                    f"{self.base_url}/chat/completions", json=payload, headers=headers
                )
        except httpx.RequestError as e:
            raise ProviderError(f"OpenAI request failed: {e}") from e

        if resp.status_code >= 400:
            raise ProviderError(f"OpenAI error {resp.status_code}: {resp.text[:300]}")

        data = resp.json()
        content = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})
        prompt_tokens = usage.get("prompt_tokens", 0)
        completion_tokens = usage.get("completion_tokens", 0)

        in_price, out_price = PRICING.get(model, PRICING["default"])
        cost = (prompt_tokens / 1000) * in_price + (completion_tokens / 1000) * out_price

        return ProviderResult(
            content=content,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            estimated_cost_usd=round(cost, 6),
        )
