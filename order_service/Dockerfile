FROM python:3.11
RUN pip install opentelemetry-sdk \
            opentelemetry-exporter-otlp \
            opentelemetry-instrumentation-fastapi \
            opentelemetry-instrumentation-pika \
            opentelemetry-instrumentation-logging
RUN pip install fastapi uvicorn pika
RUN pip install prometheus-fastapi-instrumentator

WORKDIR /app
COPY . .

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]
