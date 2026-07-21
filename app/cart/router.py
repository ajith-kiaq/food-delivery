from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.dependencies.jwt_bearer import verify_token

from app.cart.schemas import (
    CartCreate,
    CartUpdate,
    CartResponse
)

from app.cart.service import (
    create_cart_item,
    list_cart_items,
    update_cart_item,
    remove_cart_item,
    clear_user_cart
)

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


@router.post(
    "",
    response_model=CartResponse
)
def add_cart(
    cart: CartCreate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return create_cart_item(
        db,
        email,
        cart
    )


@router.get(
    "",
    response_model=List[CartResponse]
)
def get_cart(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return list_cart_items(
        db,
        email
    )


@router.put(
    "/{cart_id}",
    response_model=CartResponse
)
def update_cart(
    cart_id: int,
    cart: CartUpdate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return update_cart_item(
        db,
        cart_id,
        cart
    )


@router.delete("/{cart_id}")
def delete_cart(
    cart_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return remove_cart_item(
        db,
        cart_id
    )


@router.delete("/clear")
def clear_cart(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return clear_user_cart(
        db,
        email
    )