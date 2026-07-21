from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.delivery.schemas import (
    DeliveryPartnerCreate,
    DeliveryCreate,
    DeliveryStatusUpdate
)

from app.delivery.crud import (
    create_delivery_partner,
    get_all_delivery_partners,
    get_delivery_partner_by_id,
    create_delivery,
    get_delivery_by_id,
    update_delivery
)

from app.orders.crud import get_order_by_id


def register_delivery_partner(
    db: Session,
    partner_data: DeliveryPartnerCreate
):
    return create_delivery_partner(
        db,
        partner_data.full_name,
        partner_data.phone,
        partner_data.vehicle_number
    )


def list_delivery_partners(
    db: Session
):
    return get_all_delivery_partners(db)


def assign_delivery_partner(
    db: Session,
    delivery_data: DeliveryCreate
):

    order = get_order_by_id(
        db,
        delivery_data.order_id
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    partner = get_delivery_partner_by_id(
        db,
        delivery_data.delivery_partner_id
    )

    if not partner:
        raise HTTPException(
            status_code=404,
            detail="Delivery partner not found"
        )

    return create_delivery(
        db,
        delivery_data.order_id,
        delivery_data.delivery_partner_id
    )


def update_delivery_status(
    db: Session,
    delivery_id: int,
    status_data: DeliveryStatusUpdate
):

    delivery = get_delivery_by_id(
        db,
        delivery_id
    )

    if not delivery:
        raise HTTPException(
            status_code=404,
            detail="Delivery not found"
        )

    delivery.status = status_data.status

    return update_delivery(
        db,
        delivery
    )

