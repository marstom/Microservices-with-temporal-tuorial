## Architecture

```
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
```





Monitoring stack:

> Prometheus: http://localhost:9090/
> Jaeger: http://localhost:16686/
> Grafana: http://localhost:3000/


```bash
docker compose up -d --build

```


## Testing
1. install all requirements.txt

Create .env
```dotenv
RABBIT_CONTAINER_NAME="ms_rabbit"
BILLING_SERVICE_NAME="ms_billing"
NOTIFICATIONS_SERVICE_NAME="ms_notification"
JAEGER_SERVICE_NAME="ms_jaeger"
ORDERS_POSTGRES_CONN_STRING="postgresql://postgres:postgres@postgres_order_service:5432/postgres"
```

2. Run services
```azure
docker compose up -d
cd temporal
docker compose -f docker-compose-temporal.yml up -d
```
- e2e is for test the apis