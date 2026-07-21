from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.dependencies.jwt_bearer import verify_token

from app.payment.schemas import (
    PaymentCreate,
    PaymentResponse,
    PaymentStatusUpdate
)

from app.payment.service import (
    make_payment,
    list_payments,
    get_payment,
    change_payment_status
)

router = APIRouter(
    prefix="/payment",
    tags=["Payment"]
)


@router.post(
    "",
    response_model=PaymentResponse
)
def create_payment_api(
    payment: PaymentCreate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return make_payment(
        db,
        payment
    )


@router.get(
    "",
    response_model=List[PaymentResponse]
)
def get_all_payments_api(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return list_payments(db)


@router.get(
    "/{payment_id}",
    response_model=PaymentResponse
)
def get_payment_api(
    payment_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_payment(
        db,
        payment_id
    )


@router.put(
    "/{payment_id}",
    response_model=PaymentResponse
)
def update_payment_api(
    payment_id: int,
    status: PaymentStatusUpdate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return change_payment_status(
        db,
        payment_id,
        status
    )

