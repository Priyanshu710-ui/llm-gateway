from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    host: str = "0.0.0.0"
    port: int = 8000

    redis_url: str = "redis://localhost:6379/0"

    openai_api_key: str = ""
    anthropic_api_key: str = ""
    ollama_base_url: str = "http://localhost:11434"

    default_provider_order: str = "openai,anthropic,ollama"
    default_rate_limit_per_min: int = 60
    default_daily_budget_usd: float = 10.0

    otel_exporter_otlp_endpoint: str = "http://localhost:4318"
    service_name: str = "llm-gateway"

    @property
    def provider_order(self) -> list[str]:
        return [p.strip() for p in self.default_provider_order.split(",") if p.strip()]


settings = Settings()
