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


class StockItems(Base):
    __tablename__ = "stock_items"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str]
    ordered_item_code: Mapped[str] = mapped_column(unique=True)
    price: Mapped[int]
    quantity: Mapped[int]
