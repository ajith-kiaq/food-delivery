from typing import Optional
from pydantic import BaseModel


class CartCreate(BaseModel):
    menu_id: int
    quantity: int


class CartUpdate(BaseModel):
    quantity: int


class CartResponse(BaseModel):
    id: int
    user_id: int
    menu_id: int
    quantity: int

    class Config:
        from_attributes = True
