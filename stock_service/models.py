from pydantic import BaseModel


class ItemModel(BaseModel):
    name: str
    ordered_item_code: str
    price: int
    quantity: int

    model_config = {"from_attributes": True}


class ItemResponse(ItemModel):
    id: int


class ItemsResponse(BaseModel):
    items: list[ItemResponse] = []


class ItemRequest(ItemModel): ...


class StockReservationRequest(BaseModel):
    order_id: int
    item_code: str
    quantity: int


class StockReservationResponse(StockReservationRequest):
    id: int
