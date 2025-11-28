import uuid
from contextlib import asynccontextmanager
from datetime import timedelta
from random import randint

import pika
import json
import os
import loguru
from icecream import ic
from prometheus_fastapi_instrumentator import Instrumentator
from sqlalchemy import select

import db
from models import OrdersResponse, OrderRequest, OrderResponse
from workflow import OrderWorkflow

from temporalio.envconfig import ClientConfig

logger = loguru.logger

RABBIT_CONTAINER_NAME = os.getenv("RABBIT_CONTAINER_NAME", "localhost")

from fastapi import FastAPI
import pydantic
from temporalio.client import Client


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
        exchange="", routing_key="order_created", body=json.dumps(payload)
    )
    connection.close()


@app.post("/orders")
async def create_order(order: OrderRequest):
    """ """
    order_dict = order.model_dump()
    with db.SessionLocal() as sess:
        ...
        obj = db.OrderedItems(**order_dict)
        sess.add(obj)
        sess.commit()
        sess.refresh(obj)
        print(obj)
        # event = OrderResponse.model_validate(obj)
        # TODO since I use event orchestration temporal, throw away rabbit! Heres new approach
        config = ClientConfig.load_client_connect_config()
        config.setdefault("target_host", "temporal:7233")
        client = await Client.connect(**config)
        order_id = randint(1, 500)
        handle = await client.start_workflow(
            OrderWorkflow.run,
            args=[order_id, order.ordered_item_code, order.quantity],
            id=f"order-{order_id}",
            task_queue="order-queue",
            # execution_timeout=timedelta(days=3312),
        )
    logger.info("DB item added")
    # publish_order(order)
    return {"workflow_id": handle.id}


@app.get("/orders", response_model=OrdersResponse)
async def orders():
    with db.SessionLocal() as sess:
        q = select(db.OrderedItems)
        res = sess.scalars(q).all()
        logger.info(res)
    return OrdersResponse(orders=[OrderResponse.model_validate(r) for r in res])
