from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.dependencies.jwt_bearer import verify_token

from app.orders.schemas import (
    OrderCreate,
    OrderResponse,
    OrderStatusUpdate
)

from app.orders.service import (
    place_order,
    list_orders,
    get_order,
    change_order_status,
    cancel_order
)

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post(
    "",
    response_model=OrderResponse
)
def create(
    order: OrderCreate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return place_order(
        db,
        email,
        order
    )


@router.get(
    "",
    response_model=List[OrderResponse]
)
def get_all(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return list_orders(
        db,
        email
    )


@router.get(
    "/{order_id}",
    response_model=OrderResponse
)
def get_one(
    order_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_order(
        db,
        order_id
    )


@router.put(
    "/{order_id}/status",
    response_model=OrderResponse
)
def update_status(
    order_id: int,
    status: OrderStatusUpdate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return change_order_status(
        db,
        order_id,
        status
    )


@router.delete("/{order_id}")
def delete(
    order_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return cancel_order(
        db,
        order_id
    )
