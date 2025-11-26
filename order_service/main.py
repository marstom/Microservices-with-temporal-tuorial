from contextlib import asynccontextmanager

import pika
import json
import os
import loguru
from icecream import ic
from prometheus_fastapi_instrumentator import Instrumentator
from sqlalchemy import select

import db
from models import OrdersResponse, OrderRequest, OrderResponse

logger = loguru.logger

RABBIT_CONTAINER_NAME = os.getenv("RABBIT_CONTAINER_NAME", "localhost")

from fastapi import FastAPI
import pydantic

@asynccontextmanager
async def lifespan(app: FastAPI):
    db.Base.metadata.create_all(bind=db.engine)
    logger.info("DB created")
    yield
    logger.info("Server has been shut down.")

app = FastAPI(lifespan=lifespan)


Instrumentator().instrument(app).expose(app)

def publish_order(event: OrderRequest):
    payload = event.model_dump()
    logger.debug(payload)
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(RABBIT_CONTAINER_NAME)
    )
    channel = connection.channel()
    channel.queue_declare(queue="order_created")
    channel.basic_publish(
        exchange="",
        routing_key="order_created",
        body=json.dumps(payload)
    )
    connection.close()

@app.post("/orders")
async def create_order(order: OrderRequest):
    """



    """
    order_dict = order.model_dump()
    with db.SessionLocal() as sess:
        ...
        obj  = db.OrderedItems(**order_dict)
        sess.add(obj)
        sess.commit()
        sess.refresh(obj)
        print(obj)
        event = OrderResponse.model_validate(obj)
    logger.info("DB item added")
    publish_order(order)
    return {"status": "OK"}


@app.get("/orders", response_model=OrdersResponse)
async def orders():
    with db.SessionLocal() as sess:
        q = select(db.OrderedItems)
        res=sess.scalars(q).all()
        logger.info(res)
    return OrdersResponse(orders=[OrderResponse.model_validate(r) for r in res])
