from abc import ABC, abstractmethod
from dataclasses import dataclass

from app.models import ChatMessage


@dataclass
class ProviderResult:
    content: str
    prompt_tokens: int
    completion_tokens: int
    estimated_cost_usd: float


class ProviderError(Exception):
    """Raised when a provider call fails (timeout, 5xx, auth error, etc.)."""


class BaseProvider(ABC):
    name: str = "base"

    @abstractmethod
    async def chat(
        self,
        model: str,
        messages: list[ChatMessage],
        max_tokens: int,
        temperature: float,
    ) -> ProviderResult:
        raise NotImplementedError
