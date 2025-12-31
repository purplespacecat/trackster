from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.jaeger.thrift import JaegerExporter
from opentelemetry.sdk.resources import Resource, SERVICE_NAME
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from typing import Optional
from monitoring.logging_config import get_logger

logger = get_logger(__name__)


def setup_tracing(
    service_name: str,
    jaeger_endpoint: str,
    enabled: bool = True
) -> Optional[trace.Tracer]:
    """
    Configure OpenTelemetry tracing with Jaeger exporter.

    Args:
        service_name: Name of the service
        jaeger_endpoint: Jaeger collector endpoint
        enabled: Whether tracing is enabled

    Returns:
        Tracer instance if enabled, None otherwise
    """
    if not enabled:
        logger.info("Tracing is disabled")
        return None

    try:
        # Create resource with service name
        resource = Resource(attributes={
            SERVICE_NAME: service_name
        })

        # Create Jaeger exporter
        jaeger_exporter = JaegerExporter(
            collector_endpoint=jaeger_endpoint,
        )

        # Create tracer provider
        tracer_provider = TracerProvider(resource=resource)

        # Add span processor
        span_processor = BatchSpanProcessor(jaeger_exporter)
        tracer_provider.add_span_processor(span_processor)

        # Set global tracer provider
        trace.set_tracer_provider(tracer_provider)

        logger.info(
            "Tracing configured",
            service_name=service_name,
            jaeger_endpoint=jaeger_endpoint
        )

        return trace.get_tracer(__name__)

    except Exception as e:
        logger.error("Failed to setup tracing", error=str(e))
        return None


def instrument_fastapi(app) -> None:
    """
    Instrument FastAPI application with OpenTelemetry.

    Args:
        app: FastAPI application instance
    """
    try:
        FastAPIInstrumentor.instrument_app(app)
        logger.info("FastAPI instrumented with OpenTelemetry")
    except Exception as e:
        logger.error("Failed to instrument FastAPI", error=str(e))


def get_current_span() -> Optional[trace.Span]:
    """
    Get the current active span.

    Returns:
        Current span if exists, None otherwise
    """
    return trace.get_current_span()


def add_span_attributes(**attributes) -> None:
    """
    Add attributes to the current span.

    Args:
        **attributes: Key-value pairs to add as span attributes
    """
    span = get_current_span()
    if span and span.is_recording():
        for key, value in attributes.items():
            span.set_attribute(key, value)


def add_span_event(name: str, **attributes) -> None:
    """
    Add an event to the current span.

    Args:
        name: Event name
        **attributes: Event attributes
    """
    span = get_current_span()
    if span and span.is_recording():
        span.add_event(name, attributes=attributes)
