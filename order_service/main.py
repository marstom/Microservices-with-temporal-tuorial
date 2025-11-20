import opentelemetry.trace as trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.pika import PikaInstrumentor
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

import pika
import json

app = FastAPI()

# --- Tracing config ---
provider = TracerProvider()
trace.set_tracer_provider(provider)

otlp_exporter = OTLPSpanExporter(
    endpoint="http://ms_jaeger:4318/v1/traces",
)

processor = BatchSpanProcessor(otlp_exporter)
provider.add_span_processor(processor)

tracer = trace.get_tracer(__name__)

# instrument FastAPI + RabbitMQ
FastAPIInstrumentor.instrument_app(app)
PikaInstrumentor().instrument()
FastAPIInstrumentor.instrument_app(app)
Instrumentator().instrument(app).expose(app)

def publish_order(event):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters("ms_rabbit")
    )
    channel = connection.channel()
    channel.queue_declare(queue="order_created")
    channel.basic_publish(
        exchange="",
        routing_key="order_created",
        body=json.dumps(event)
    )
    connection.close()

@app.post("/order")
def create_order(user_id: int, product_id: int):
    event = {"user_id": user_id, "product_id": product_id}
    publish_order(event)
    return {"status": "order published", "event": event}
