from sqlalchemy import create_engine, Column, Integer, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Mapped, relationship
import os
from sqlalchemy.testing.schema import mapped_column


SQLALCHEMY_DATABASE_URL = os.getenv(
    "STOCK_POSTGRES_CONN_STRING",
    "postgresql://postgres:postgres@localhost:5432/postgres",
)
print("-------------------")
print(SQLALCHEMY_DATABASE_URL)
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


class StockItems(Base):
    __tablename__ = "stock_items"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str]
    ordered_item_code: Mapped[str] = mapped_column(unique=True)
    price: Mapped[int]
    quantity: Mapped[int]

    # reservations: Mapped[list["StockReservation"]] = relationship(back_populates="item")


class StockReservation(Base):
    __tablename__ = "stock_reservations"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    order_id: Mapped[int]
    item_code: Mapped[str] = mapped_column(ForeignKey("stock_items.ordered_item_code"))
    quantity: Mapped[int]
