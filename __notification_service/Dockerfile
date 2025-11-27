FROM python:3.11
RUN pip install opentelemetry-sdk \
            opentelemetry-exporter-otlp \
            opentelemetry-instrumentation-fastapi \
            opentelemetry-instrumentation-pika \
            opentelemetry-instrumentation-logging
RUN pip install pika loguru
RUN pip install prometheus-fastapi-instrumentator
WORKDIR /app
COPY .env .
COPY . .
CMD ["python", "main.py"]
