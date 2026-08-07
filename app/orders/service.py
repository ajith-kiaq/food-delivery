from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.kafka.producer import send_event

from app.orders.schemas import (
    OrderCreate,
    OrderStatusUpdate
)

from app.orders.crud import (
    create_order,
    create_order_item,
    get_orders_by_user,
    get_order_by_id,
    update_order,
    delete_order
)

from app.users.crud import get_user_by_email
from app.restaurants.crud import get_restaurant_by_id
from app.cart.crud import (
    get_cart_by_user,
    clear_cart
)


def place_order(
    db: Session,
    email: str,
    order_data: OrderCreate
):
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    print("========== ORDER DEBUG ==========")
    print("Logged in User:", user.email)
    print("Restaurant ID received:", order_data.restaurant_id)

    restaurant = get_restaurant_by_id(
        db,
        order_data.restaurant_id
    )

    print("Restaurant object:", restaurant)
    print("=================================")

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    cart_items = get_cart_by_user(
        db,
        user.id
    )

    if len(cart_items) == 0:
        raise HTTPException(
            status_code=400,
            detail="Cart is empty"
        )

    total = 0

    for item in cart_items:
        total += item.menu.price * item.quantity

    order = create_order(
        db,
        user.id,
        restaurant.id,
        total
    )

    for item in cart_items:
        create_order_item(
            db,
            order.id,
            item.menu_id,
            item.quantity,
            item.menu.price
        )

    clear_cart(
        db,
        user.id
    )

    # Publish Kafka Event
    send_event(
        "order_created",
        {
            "order_id": order.id,
            "user_id": user.id,
            "restaurant_id": restaurant.id,
            "total_amount": order.total_amount
        }
    )

    print("Kafka Event Published Successfully")

    return order


def list_orders(
    db: Session,
    email: str
):
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return get_orders_by_user(
        db,
        user.id
    )


def get_order(
    db: Session,
    order_id: int
):
    order = get_order_by_id(
        db,
        order_id
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order


def change_order_status(
    db: Session,
    order_id: int,
    status_data: OrderStatusUpdate
):
    order = get_order_by_id(
        db,
        order_id
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    order.status = status_data.status

    return update_order(
        db,
        order
    )


def cancel_order(
    db: Session,
    order_id: int
):
    order = get_order_by_id(
        db,
        order_id
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    delete_order(
        db,
        order
    )

    return {
        "message": "Order cancelled successfully"
    }