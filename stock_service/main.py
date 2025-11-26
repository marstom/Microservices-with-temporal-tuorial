import time
from contextlib import asynccontextmanager
from threading import Thread

import pika
import json
import os
import loguru
from prometheus_fastapi_instrumentator import Instrumentator
from sqlalchemy import select

import db
from models import ItemsResponse, ItemRequest, ItemResponse

logger = loguru.logger

RABBIT_CONTAINER_NAME = os.getenv("RABBIT_CONTAINER_NAME", "localhost")

from fastapi import FastAPI
import pydantic


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.Base.metadata.create_all(bind=db.engine)
    logger.info("DB created")

    # start rabbit consumer thread
    consumer_thread = Thread(target=take_from_stock_on_order, daemon=True)
    consumer_thread.start()

    yield
    logger.info("Server has been shut down.")


app = FastAPI(lifespan=lifespan)


Instrumentator().instrument(app).expose(app)

# def publish_order(event):
#     connection = pika.BlockingConnection(
#         pika.ConnectionParameters(RABBIT_CONTAINER_NAME)
#     )
#     channel = connection.channel()
#     channel.queue_declare(queue="order_created")
#     channel.basic_publish(
#         exchange="",
#         routing_key="order_created",
#         body=json.dumps(event)
#     )
#     connection.close()


# services


# def callback(ch, method, properties, body):
#     event = json.loads(body)
#     logger.info("Notification: sending email to user:", event["user_id"])


# TODO is it better option than thread??
def callback(ch, method, properties, body):
    event = json.loads(body)
    logger.debug(body)
    ordered_item_code = event["ordered_item_code"]

    logger.info(f"Stock: ordering item {ordered_item_code}, decreasing stock")

    with db.SessionLocal() as sess:
        q = select(db.StockItems).where(
            db.StockItems.ordered_item_code == ordered_item_code
        )
        item = sess.scalar(q)

        # item = sess.get(db.StockItems, ordered_item_code)
        if not item:
            logger.error(f"Item {ordered_item_code} not in stock")
            return

        if item.quantity <= 0:
            logger.warning(f"Item {ordered_item_code} OUT OF STOCK")
            return

        item.quantity -= 1
        sess.commit()

        logger.info(
            f"Stock updated. Item {ordered_item_code} now has {item.quantity} left."
        )


def take_from_stock_on_order():
    time.sleep(1)  # wait so RabbitMQ is up
    logger.info("Starting RabbitMQ consumer for stock service...")

    connection = pika.BlockingConnection(pika.ConnectionParameters(host="ms_rabbit"))
    channel = connection.channel()
    channel.queue_declare(queue="order_created")
    channel.basic_consume(
        queue="order_created", on_message_callback=callback, auto_ack=True
    )

    logger.info("Stock consumer is now waiting for events...")
    channel.start_consuming()


# endpoints


@app.post("/items")
async def create_item(order: ItemRequest):
    order = order.model_dump()
    with db.SessionLocal() as sess:
        sess.add(db.StockItems(**order))
        sess.commit()
    return {"status": "OK"}


@app.get("/items", response_model=ItemsResponse)
async def orders():
    with db.SessionLocal() as sess:
        q = select(db.StockItems)
        res = sess.scalars(q).all()
        logger.info(res)
    return ItemsResponse(items=[ItemResponse.model_validate(r) for r in res])
