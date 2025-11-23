from pydantic import BaseModel

class OrderModel(BaseModel):
    user_id: int
    name: str
    price: int
    note: str | None = None

    model_config = {
        "from_attributes": True
    }

class OrderResponse(OrderModel):
    id: int

class OrdersResponse(BaseModel):
    orders: list[OrderResponse] = []

class OrderRequest(OrderModel):
    ...

