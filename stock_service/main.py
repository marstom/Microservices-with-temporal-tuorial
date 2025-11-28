import os
from contextlib import asynccontextmanager

import loguru
from icecream import ic
from prometheus_fastapi_instrumentator import Instrumentator
from sqlalchemy import select

import db
from models import ItemsResponse, ItemRequest, ItemResponse, StockReservationRequest

logger = loguru.logger

RABBIT_CONTAINER_NAME = os.getenv("RABBIT_CONTAINER_NAME", "localhost")

from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.Base.metadata.create_all(bind=db.engine)
    logger.info("DB created")
    yield
    logger.info("Server has been shut down.")


app = FastAPI(lifespan=lifespan)


Instrumentator().instrument(app).expose(app)


#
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
    """

    # TODO when work with temporal it MUST be indepontend
    """
    reservation = reservation.model_dump()
    # raise Exception("oooops!")
    with db.SessionLocal() as sess:
        sess.add(db.StockReservation(**reservation))

        q = select(db.StockItems).where(
            db.StockItems.ordered_item_code == reservation["item_code"]
        )
        item = sess.scalar(q)
        item.quantity -= 1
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
