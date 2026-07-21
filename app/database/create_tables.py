from app.database.connection import engine, Base, SessionLocal

from app.models.role import Role
from app.models.user import User

from app.database.seed_roles import seed_roles

from app.restaurants.models import Restaurant
from app.menu.models import Menu
from app.cart.models import Cart
from app.orders.models import Order
from app.orders.models import OrderItem
from app.delivery.models import DeliveryPartner
from app.delivery.models import Delivery
from app.payment.models import Payment
from app.reviews.models import Review


def create_tables():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()

    try:
        seed_roles(db)
    finally:
        db.close()