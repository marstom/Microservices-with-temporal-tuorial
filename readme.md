
┌────────────────┐          (Publish)             
│  Order Service │ ───────────────────────────┐
└────────────────┘                            │
                                               ▼
                                        ┌─────────────┐
                                        │  RabbitMQ   │
                                        └─────────────┘
                                               ▲
                   (Consume)                   │        (Consume)
         ┌─────────────────────┐               │    ┌────────────────────┐
         │  Billing Service    │ <─────────────┘    │ Notification Svc   │
         └─────────────────────┘                    └────────────────────┘






Monitoring stack:

Prometheus: http://localhost:3000/
Jaeger: http://localhost:16686/
Grafana: http://localhost:3000/


```sh
docker compose up -d --build

```