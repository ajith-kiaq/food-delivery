
from sqlalchemy.orm import Session

from app.orders.models import (
    Order,
    OrderItem
)


def create_order(
    db: Session,
    user_id: int,
    restaurant_id: int,
    total_amount: float
):

    order = Order(
        user_id=user_id,
        restaurant_id=restaurant_id,
        total_amount=total_amount
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    return order


def create_order_item(
    db: Session,
    order_id: int,
    menu_id: int,
    quantity: int,
    price: float
):

    item = OrderItem(
        order_id=order_id,
        menu_id=menu_id,
        quantity=quantity,
        price=price
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return item


def get_orders_by_user(
    db: Session,
    user_id: int
):
    return (
        db.query(Order)
        .filter(Order.user_id == user_id)
        .all()
    )


def get_order_by_id(
    db: Session,
    order_id: int
):
    return (
        db.query(Order)
        .filter(Order.id == order_id)
        .first()
    )


def update_order(
    db: Session,
    order: Order
):
    db.commit()
    db.refresh(order)
    return order


def delete_order(
    db: Session,
    order: Order
):
    db.delete(order)
    db.commit()