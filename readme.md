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
- e2e is for test the apis