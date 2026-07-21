from typing import List
from pydantic import BaseModel, ConfigDict


class OrderCreate(BaseModel):
    restaurant_id: int


class OrderItemResponse(BaseModel):
    id: int
    menu_id: int
    quantity: int
    price: float

    model_config = ConfigDict(from_attributes=True)


class OrderResponse(BaseModel):
    id: int
    user_id: int
    restaurant_id: int
    total_amount: float
    status: str
    items: List[OrderItemResponse] = []

    model_config = ConfigDict(from_attributes=True)


class OrderStatusUpdate(BaseModel):
    status: str
