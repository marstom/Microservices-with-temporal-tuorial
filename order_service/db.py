from sqlalchemy import create_engine, Column, Integer
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Mapped
import os
from sqlalchemy.testing.schema import mapped_column

SQLALCHEMY_DATABASE_URL = os.getenv(
    "ORDERS_POSTGRES_CONN_STRING",
    "postgresql://postgres:postgres@localhost:5432/postgres",
)

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


class OrderedItems(Base):
    __tablename__ = "ordered_items"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    ordered_item_code: Mapped[str]
    quantity: Mapped[int]
    user_id: Mapped[int]
    # name: Mapped[str | None]
    # price: Mapped[int | None]
    # note: Mapped[str | None]
