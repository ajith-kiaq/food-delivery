from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.dependencies.jwt_bearer import verify_token

from app.admin.schemas import DashboardResponse

from app.admin.service import (
    get_dashboard,
    get_all_users,
    block_user,
    unblock_user,
    get_all_restaurants,
    block_restaurant,
    unblock_restaurant,
    get_all_orders,
    get_all_payments,
    get_all_delivery_partners,
    get_all_reviews
)

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.get(
    "/dashboard",
    response_model=DashboardResponse
)
def dashboard(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_dashboard(db)


@router.get("/users")
def users(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_all_users(db)


@router.put("/users/{user_id}/block")
def block_user_api(
    user_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return block_user(db, user_id)


@router.put("/users/{user_id}/unblock")
def unblock_user_api(
    user_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return unblock_user(db, user_id)


@router.get("/restaurants")
def restaurants(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_all_restaurants(db)


@router.put("/restaurants/{restaurant_id}/block")
def block_restaurant_api(
    restaurant_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return block_restaurant(db, restaurant_id)


@router.put("/restaurants/{restaurant_id}/unblock")
def unblock_restaurant_api(
    restaurant_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return unblock_restaurant(db, restaurant_id)


@router.get("/orders")
def orders(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_all_orders(db)


@router.get("/payments")
def payments(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_all_payments(db)


@router.get("/delivery-partners")
def delivery_partners(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_all_delivery_partners(db)


@router.get("/reviews")
def reviews(
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_all_reviews(db)