from sqlalchemy.orm import Session

from app.payment.models import Payment


def create_payment(
    db: Session,
    order_id: int,
    amount: float,
    payment_method: str,
    transaction_id: str
):

    payment = Payment(
        order_id=order_id,
        amount=amount,
        payment_method=payment_method,
        transaction_id=transaction_id
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment


def get_all_payments(
    db: Session
):

    return db.query(Payment).all()


def get_payment_by_id(
    db: Session,
    payment_id: int
):

    return (
        db.query(Payment)
        .filter(
            Payment.id == payment_id
        )
        .first()
    )


def update_payment(
    db: Session,
    payment: Payment
):

    db.commit()
    db.refresh(payment)

    return payment
