import time
from contextlib import asynccontextmanager
from threading import Thread

import pika
import json
import os
import loguru
from icecream import ic
from prometheus_fastapi_instrumentator import Instrumentator
from sqlalchemy import select

import db
from models import ItemsResponse, ItemRequest, ItemResponse, StockReservationRequest

logger = loguru.logger

RABBIT_CONTAINER_NAME = os.getenv("RABBIT_CONTAINER_NAME", "localhost")

from fastapi import FastAPI
import pydantic


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.Base.metadata.create_all(bind=db.engine)
    logger.info("DB created")

    # start rabbit consumer thread
    # consumer_thread = Thread(target=take_from_stock_on_order, daemon=True)
    # consumer_thread.start()

    yield
    logger.info("Server has been shut down.")


app = FastAPI(lifespan=lifespan)


Instrumentator().instrument(app).expose(app)


# # TODO is it better option than thread??
# def callback(ch, method, properties, body):
#     event = json.loads(body)
#     logger.debug(body)
#     ordered_item_code = event["ordered_item_code"]
#
#     logger.info(f"Stock: ordering item {ordered_item_code}, decreasing stock")
#
#     with db.SessionLocal() as sess:
#         q = select(db.StockItems).where(
#             db.StockItems.ordered_item_code == ordered_item_code
#         )
#         item = sess.scalar(q)
#
#         # item = sess.get(db.StockItems, ordered_item_code)
#         if not item:
#             logger.error(f"Item {ordered_item_code} not in stock")
#             return
#
#         if item.quantity <= 0:
#             logger.warning(f"Item {ordered_item_code} OUT OF STOCK")
#             return
#
#         item.quantity -= 1
#         sess.commit()
#
#         logger.info(
#             f"Stock updated. Item {ordered_item_code} now has {item.quantity} left."
#         )
#
#
# def take_from_stock_on_order():
#     time.sleep(1)  # wait so RabbitMQ is up
#     logger.info("Starting RabbitMQ consumer for stock service...")
#
#     connection = pika.BlockingConnection(pika.ConnectionParameters(host="ms_rabbit"))
#     channel = connection.channel()
#     channel.queue_declare(queue="order_created")
#     channel.basic_consume(
#         queue="order_created", on_message_callback=callback, auto_ack=True
#     )
#
#     logger.info("Stock consumer is now waiting for events...")
#     channel.start_consuming()
#

# endpoints


@app.post("/items")
async def create_item(order: ItemRequest):
    order = order.model_dump()
    with db.SessionLocal() as sess:
        ic(order)
        sess.add(db.StockItems(**order))
        sess.commit()
    return {"status": "OK"}


@app.post("/reservations", response_model=StockReservationRequest)
async def reserve_stock(reservation: StockReservationRequest):
    reservation = reservation.model_dump()
    with db.SessionLocal() as sess:
        # sess.add(db.StockReservation())
        sess.add(db.StockReservation(**reservation))
        sess.commit()
    return reservation


@app.get("/reservations", response_model=list[StockReservationRequest])
async def get_reservations():
    with db.SessionLocal() as sess:
        q = select(db.StockReservation)
        result = sess.scalars(q).fetchall()
        logger.info(result)
    return result


@app.get("/items", response_model=ItemsResponse)
async def orders():
    with db.SessionLocal() as sess:
        q = select(db.StockItems)
        res = sess.scalars(q).all()
        logger.info(res)
    return ItemsResponse(items=[ItemResponse.model_validate(r) for r in res])
