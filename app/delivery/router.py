from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.dependencies.jwt_bearer import verify_token

from app.delivery.schemas import (
    DeliveryPartnerCreate,
    DeliveryPartnerResponse,
    DeliveryCreate,
    DeliveryResponse,
    DeliveryStatusUpdate
)

from app.delivery.service import (
    register_delivery_partner,
    list_delivery_partners,
    assign_delivery_partner,
    update_delivery_status
)

router = APIRouter(
    prefix="/delivery",
    tags=["Delivery"]
)


@router.post(
    "/partners",
    response_model=DeliveryPartnerResponse
)
def create_partner(
    partner: DeliveryPartnerCreate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return register_delivery_partner(
        db,
        partner
    )


@router.get(
    "/partners",
    response_model=List[DeliveryPartnerResponse]
)
def get_partners(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return list_delivery_partners(db)


@router.post(
    "",
    response_model=DeliveryResponse
)
def assign_partner(
    delivery: DeliveryCreate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return assign_delivery_partner(
        db,
        delivery
    )


@router.put(
    "/{delivery_id}",
    response_model=DeliveryResponse
)
def update_status(
    delivery_id: int,
    status: DeliveryStatusUpdate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return update_delivery_status(
        db,
        delivery_id,
        status
    )

