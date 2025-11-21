import pika
import json
import os
import loguru
from prometheus_fastapi_instrumentator import Instrumentator
import db

logger = loguru.logger

RABBIT_CONTAINER_NAME = os.getenv("RABBIT_CONTAINER_NAME", "localhost")

from fastapi import FastAPI

app = FastAPI()




Instrumentator().instrument(app).expose(app)


db.Base.metadata.create_all(bind=db.engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    items["foo"] = {"name": "Fighters"}
    items["bar"] = {"name": "Tenders"}
    yield
    # clean up items
    items.clear()


def publish_order(event):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(RABBIT_CONTAINER_NAME)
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
