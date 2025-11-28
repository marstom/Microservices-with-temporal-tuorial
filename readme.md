

## Monitoring stack:

> Prometheus: http://localhost:9090/
> Jaeger: http://localhost:16686/
> Grafana: http://localhost:3000/


## Run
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
STOCK_POSTGRES_CONN_STRING="postgresql://postgres:postgres@postgres_stock_service:5432/postgres"
```

2. Run services
```sh
# run temporal - microservices orchestrator
cd ./temporal
docker compose -f docker-compose-temporal.yml up -d
cd ..
docker compose up -d

./e2e.py --help # api interaction
```
Then go to temporal dashboard http://localhost:8080/namespaces/default/workflows

Look also at docker logs
```dotenv
ms_stock
ms_order
ms_order_worker
```

Monitoring, prometheus: http://0.0.0.0:9090/

