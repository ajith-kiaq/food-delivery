from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey
)
from sqlalchemy.orm import relationship

from app.database.connection import Base


class DeliveryPartner(Base):
    __tablename__ = "delivery_partners"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String, nullable=False)

    phone = Column(String, unique=True, nullable=False)

    vehicle_number = Column(String, nullable=False)

    status = Column(
        String,
        default="AVAILABLE"
    )


class Delivery(Base):
    __tablename__ = "deliveries"

    id = Column(Integer, primary_key=True, index=True)

    order_id = Column(
        Integer,
        ForeignKey("orders.id"),
        nullable=False
    )

    delivery_partner_id = Column(
        Integer,
        ForeignKey("delivery_partners.id"),
        nullable=False
    )

    status = Column(
        String,
        default="ASSIGNED"
    )

    order = relationship("Order")
    delivery_partner = relationship("DeliveryPartner")
