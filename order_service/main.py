from contextlib import asynccontextmanager

import pika
import json
import os
import loguru
from prometheus_fastapi_instrumentator import Instrumentator
import db

logger = loguru.logger

RABBIT_CONTAINER_NAME = os.getenv("RABBIT_CONTAINER_NAME", "localhost")

from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Start")
    print("Startsdfasdf fdfasf sadfasj fa 2")
    db.Base.metadata.create_all(bind=db.engine)
    yield
    print("Server has been shut down.")

app = FastAPI(lifespan=lifespan)


Instrumentator().instrument(app).expose(app)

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


@app.get("/hello")
def hello():
    return "Hello"