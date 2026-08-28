import logging

from app.models import ChatCompletionRequest, ChatCompletionResponse
from app.providers.anthropic_provider import AnthropicProvider
from app.providers.base import ProviderError
from app.providers.ollama_provider import OllamaProvider
from app.providers.openai_provider import OpenAIProvider
from app.telemetry import PROVIDER_FALLBACK_COUNT

logger = logging.getLogger("llm-gateway")

PROVIDERS = {
    "openai": OpenAIProvider(),
    "anthropic": AnthropicProvider(),
    "ollama": OllamaProvider(),
}


class AllProvidersFailedError(Exception):
    def __init__(self, chain: list[str], last_error: str):
        self.chain = chain
        self.last_error = last_error
        super().__init__(f"All providers failed: {chain}. Last error: {last_error}")


async def route_chat_completion(
    req: ChatCompletionRequest, default_order: list[str]
) -> ChatCompletionResponse:
    """
    Tries providers in order until one succeeds. Each failure is recorded
    as a fallback metric and logged, then the next provider is attempted.
    """
    order = req.provider_order or default_order
    attempted: list[str] = []
    last_error = ""

    for i, provider_name in enumerate(order):
        provider = PROVIDERS.get(provider_name)
        if provider is None:
            logger.warning("Unknown provider '%s' in routing order, skipping", provider_name)
            continue

        attempted.append(provider_name)
        try:
            result = await provider.chat(
                model=req.model,
                messages=req.messages,
                max_tokens=req.max_tokens,
                temperature=req.temperature,
            )
            return ChatCompletionResponse(
                provider_used=provider_name,
                model=req.model,
                content=result.content,
                prompt_tokens=result.prompt_tokens,
                completion_tokens=result.completion_tokens,
                estimated_cost_usd=result.estimated_cost_usd,
                fallback_chain=attempted,
            )
        except ProviderError as e:
            last_error = str(e)
            logger.warning("Provider '%s' failed: %s", provider_name, last_error)
            if i + 1 < len(order):
                next_provider = order[i + 1]
                PROVIDER_FALLBACK_COUNT.labels(
                    from_provider=provider_name, to_provider=next_provider
                ).inc()
            continue

    raise AllProvidersFailedError(chain=attempted, last_error=last_error)
