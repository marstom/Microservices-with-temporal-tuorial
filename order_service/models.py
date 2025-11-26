from pydantic import BaseModel, ConfigDict


class OrderModel(BaseModel):
    ordered_item_code: str
    user_id: int
    quantity: int
    # name: str | None
    # price: int | None
    # note: str | None

    model_config = {
        "from_attributes": True
    }

# Resp
class OrderResponse(OrderModel):
    id: int


class OrdersResponse(BaseModel):
    orders: list[OrderResponse] = []

# Req
class OrderRequest(OrderModel):
    ...
