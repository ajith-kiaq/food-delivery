from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.user import User
from app.restaurants.models import Restaurant
from app.orders.models import Order
from app.payment.models import Payment
from app.delivery.models import DeliveryPartner
from app.reviews.models import Review


def get_dashboard(db: Session):

    return {
        "total_users": db.query(User).count(),
        "total_restaurants": db.query(Restaurant).count(),
        "total_orders": db.query(Order).count(),
        "total_payments": db.query(Payment).count(),
        "total_delivery_partners": db.query(
            DeliveryPartner
        ).count(),
        "total_reviews": db.query(
            Review
        ).count()
    }


def get_all_users(
    db: Session
):
    return db.query(User).all()


def block_user(
    db: Session,
    user_id: int
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.status = "BLOCKED"

    db.commit()

    db.refresh(user)

    return {
        "message": "User blocked successfully"
    }


def unblock_user(
    db: Session,
    user_id: int
):

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.status = "ACTIVE"

    db.commit()

    db.refresh(user)

    return {
        "message": "User unblocked successfully"
    }


def get_all_restaurants(
    db: Session
):
    return db.query(Restaurant).all()


def block_restaurant(
    db: Session,
    restaurant_id: int
):

    restaurant = db.query(
        Restaurant
    ).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    restaurant.status = "BLOCKED"

    db.commit()

    db.refresh(restaurant)

    return {
        "message": "Restaurant blocked successfully"
    }


def unblock_restaurant(
    db: Session,
    restaurant_id: int
):

    restaurant = db.query(
        Restaurant
    ).filter(
        Restaurant.id == restaurant_id
    ).first()

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    restaurant.status = "ACTIVE"

    db.commit()

    db.refresh(restaurant)

    return {
        "message": "Restaurant unblocked successfully"
    }


def get_all_orders(
    db: Session
):
    return db.query(Order).all()


def get_all_payments(
    db: Session
):
    return db.query(Payment).all()


def get_all_delivery_partners(
    db: Session
):
    return db.query(
        DeliveryPartner
    ).all()


def get_all_reviews(
    db: Session
):
    return db.query(
        Review
    ).all()

