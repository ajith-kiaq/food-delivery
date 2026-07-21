import uuid

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.payment.schemas import (
    PaymentCreate,
    PaymentStatusUpdate
)

from app.payment.crud import (
    create_payment,
    get_all_payments,
    get_payment_by_id,
    update_payment
)

from app.orders.crud import get_order_by_id


def make_payment(
    db: Session,
    payment_data: PaymentCreate
):
    """
    Create a payment for an order.
    """

    print("=" * 50)
    print("Payment Request Received")
    print("Order ID:", payment_data.order_id)
    print("Payment Method:", payment_data.payment_method)

    order = get_order_by_id(
        db,
        payment_data.order_id
    )

    print("Fetched Order:", order)
    print("=" * 50)

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    transaction_id = str(uuid.uuid4())

    payment = create_payment(
        db=db,
        order_id=order.id,
        amount=order.total_amount,
        payment_method=payment_data.payment_method,
        transaction_id=transaction_id
    )

    payment.payment_status = "SUCCESS"

    return update_payment(
        db,
        payment
    )


def list_payments(
    db: Session
):
    return get_all_payments(db)


def get_payment(
    db: Session,
    payment_id: int
):

    payment = get_payment_by_id(
        db,
        payment_id
    )

    if payment is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    return payment


def change_payment_status(
    db: Session,
    payment_id: int,
    status_data: PaymentStatusUpdate
):

    payment = get_payment_by_id(
        db,
        payment_id
    )

    if payment is None:
        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    payment.payment_status = status_data.payment_status

    return update_payment(
        db,
        payment
    )