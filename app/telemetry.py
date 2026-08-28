import logging

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from prometheus_client import Counter, Histogram

from app.config import settings

logger = logging.getLogger("llm-gateway")

# --- Prometheus metrics ---
REQUEST_COUNT = Counter(
    "gateway_requests_total",
    "Total chat completion requests",
    ["team_id", "provider", "model", "status"],
)

REQUEST_LATENCY = Histogram(
    "gateway_request_latency_seconds",
    "Latency of chat completion requests",
    ["provider"],
)

PROVIDER_FALLBACK_COUNT = Counter(
    "gateway_provider_fallback_total",
    "Number of times a provider failed and the gateway fell back to the next one",
    ["from_provider", "to_provider"],
)

RATE_LIMITED_COUNT = Counter(
    "gateway_rate_limited_total",
    "Requests rejected due to rate limiting",
    ["team_id"],
)

BUDGET_EXCEEDED_COUNT = Counter(
    "gateway_budget_exceeded_total",
    "Requests rejected due to exceeded daily budget",
    ["team_id"],
)

TOKENS_USED = Counter(
    "gateway_tokens_total",
    "Tokens consumed",
    ["team_id", "provider", "kind"],  # kind = prompt|completion
)


def setup_tracing(app):
    resource = Resource.create({"service.name": settings.service_name})
    provider = TracerProvider(resource=resource)
    try:
        exporter = OTLPSpanExporter(
            endpoint=f"{settings.otel_exporter_otlp_endpoint}/v1/traces"
        )
        provider.add_span_processor(BatchSpanProcessor(exporter))
    except Exception as e:  # pragma: no cover
        logger.warning("OTLP exporter not configured: %s", e)

    trace.set_tracer_provider(provider)
    FastAPIInstrumentor.instrument_app(app)
    return trace.get_tracer(settings.service_name)
