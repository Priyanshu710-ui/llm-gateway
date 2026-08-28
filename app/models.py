from typing import Optional

from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatCompletionRequest(BaseModel):
    model: str = Field(..., description="Model name, e.g. gpt-4o-mini, claude-sonnet-5, llama3")
    messages: list[ChatMessage]
    max_tokens: int = 512
    temperature: float = 0.7
    # Optional override of provider fallback order for this request
    provider_order: Optional[list[str]] = None


class ChatCompletionResponse(BaseModel):
    provider_used: str
    model: str
    content: str
    prompt_tokens: int = 0
    completion_tokens: int = 0
    estimated_cost_usd: float = 0.0
    fallback_chain: list[str] = []


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
