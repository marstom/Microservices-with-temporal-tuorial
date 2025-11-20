
import pika, json
import loguru




import opentelemetry.trace as trace

from prometheus_client import Counter, start_http_server
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.pika import PikaInstrumentor
from opentelemetry.instrumentation.logging import LoggingInstrumentor

# ------------------------
# TRACING
# ------------------------
provider = TracerProvider()
trace.set_tracer_provider(provider)

exporter = OTLPSpanExporter(
    endpoint="http://ms_jaeger:4318/v1/traces",
)

processor = BatchSpanProcessor(exporter)
provider.add_span_processor(processor)

PikaInstrumentor().instrument()
LoggingInstrumentor().instrument(set_logging_format=True)

tracer = trace.get_tracer(__name__)

# ------------------------
# METRICS (optional)
# ------------------------
orders_processed = Counter("notification_service_notified", "Notification")

# expose metrics on port 9101
start_http_server(9101)








logger = loguru.logger

def callback(ch, method, properties, body):
    event = json.loads(body)
    logger.info("Notification: sending email to user:", event["user_id"])

def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="ms_rabbit")
    )
    channel = connection.channel()
    channel.queue_declare(queue="order_created")
    channel.basic_consume(
        queue="order_created",
        on_message_callback=callback,
        auto_ack=True
    )
    logger.info("Notification service waiting for events...")
    channel.start_consuming()

if __name__ == "__main__":
    main()
