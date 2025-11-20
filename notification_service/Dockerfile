FROM python:3.11
RUN pip install opentelemetry-sdk \
            opentelemetry-exporter-otlp \
            opentelemetry-instrumentation-fastapi \
            opentelemetry-instrumentation-pika \
            opentelemetry-instrumentation-logging
RUN pip install pika loguru
WORKDIR /app
COPY . .
CMD ["python", "main.py"]
