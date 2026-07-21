
from sqlalchemy.orm import Session

from app.delivery.models import (
    DeliveryPartner,
    Delivery
)


def create_delivery_partner(
    db: Session,
    full_name: str,
    phone: str,
    vehicle_number: str
):

    partner = DeliveryPartner(
        full_name=full_name,
        phone=phone,
        vehicle_number=vehicle_number
    )

    db.add(partner)
    db.commit()
    db.refresh(partner)

    return partner


def get_all_delivery_partners(
    db: Session
):
    return db.query(
        DeliveryPartner
    ).all()


def get_delivery_partner_by_id(
    db: Session,
    partner_id: int
):
    return (
        db.query(DeliveryPartner)
        .filter(
            DeliveryPartner.id == partner_id
        )
        .first()
    )


def create_delivery(
    db: Session,
    order_id: int,
    partner_id: int
):

    delivery = Delivery(
        order_id=order_id,
        delivery_partner_id=partner_id
    )

    db.add(delivery)
    db.commit()
    db.refresh(delivery)

    return delivery


def get_delivery_by_id(
    db: Session,
    delivery_id: int
):

    return (
        db.query(Delivery)
        .filter(
            Delivery.id == delivery_id
        )
        .first()
    )


def update_delivery(
    db: Session,
    delivery: Delivery
):

    db.commit()
    db.refresh(delivery)

    return delivery