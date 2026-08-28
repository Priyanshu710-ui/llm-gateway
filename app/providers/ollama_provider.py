import httpx

from app.config import settings
from app.models import ChatMessage
from app.providers.base import BaseProvider, ProviderError, ProviderResult


class OllamaProvider(BaseProvider):
    """Local provider — no per-token cost, used as a free last-resort fallback."""

    name = "ollama"

    def __init__(self):
        self.base_url = settings.ollama_base_url

    async def chat(
        self,
        model: str,
        messages: list[ChatMessage],
        max_tokens: int,
        temperature: float,
    ) -> ProviderResult:
        payload = {
            "model": model,
            "messages": [m.model_dump() for m in messages],
            "stream": False,
            "options": {"temperature": temperature, "num_predict": max_tokens},
        }

        try:
            async with httpx.AsyncClient(timeout=60.0) as client:
                resp = await client.post(f"{self.base_url}/api/chat", json=payload)
        except httpx.RequestError as e:
            raise ProviderError(f"Ollama request failed: {e}") from e

        if resp.status_code >= 400:
            raise ProviderError(f"Ollama error {resp.status_code}: {resp.text[:300]}")

        data = resp.json()
        content = data.get("message", {}).get("content", "")
        prompt_tokens = data.get("prompt_eval_count", 0)
        completion_tokens = data.get("eval_count", 0)

        return ProviderResult(
            content=content,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            estimated_cost_usd=0.0,
        )
