from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.cart.schemas import (
    CartCreate,
    CartUpdate
)

from app.cart.crud import (
    add_to_cart,
    get_cart_by_user,
    get_cart_item,
    update_cart,
    delete_cart_item,
    clear_cart
)

from app.users.crud import get_user_by_email
from app.menu.crud import get_menu_by_id


def create_cart_item(
    db: Session,
    email: str,
    cart_data: CartCreate
):
    """
    Add an item to the cart.
    """

    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    menu = get_menu_by_id(
        db,
        cart_data.menu_id
    )

    if not menu:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    return add_to_cart(
        db,
        user.id,
        cart_data.menu_id,
        cart_data.quantity
    )


def list_cart_items(
    db: Session,
    email: str
):
    """
    View logged-in user's cart.
    """

    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return get_cart_by_user(
        db,
        user.id
    )


def update_cart_item(
    db: Session,
    cart_id: int,
    cart_data: CartUpdate
):
    """
    Update quantity.
    """

    cart = get_cart_item(
        db,
        cart_id
    )

    if not cart:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    cart.quantity = cart_data.quantity

    return update_cart(
        db,
        cart
    )


def remove_cart_item(
    db: Session,
    cart_id: int
):
    """
    Delete one cart item.
    """

    cart = get_cart_item(
        db,
        cart_id
    )

    if not cart:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    delete_cart_item(
        db,
        cart
    )

    return {
        "message": "Cart item deleted successfully"
    }


def clear_user_cart(
    db: Session,
    email: str
):
    """
    Clear entire cart.
    """

    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    clear_cart(
        db,
        user.id
    )

    return {
        "message": "Cart cleared successfully"
    }