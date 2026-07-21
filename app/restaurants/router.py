from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.dependencies.jwt_bearer import verify_token

from app.restaurants.schemas import (
    RestaurantCreate,
    RestaurantUpdate,
    RestaurantResponse
)

from app.restaurants.service import (
    add_restaurant,
    list_restaurants,
    get_restaurant,
    edit_restaurant,
    remove_restaurant
)

router = APIRouter(
    prefix="/restaurants",
    tags=["Restaurants"]
)


@router.post(
    "",
    response_model=RestaurantResponse
)
def create(
    restaurant: RestaurantCreate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return add_restaurant(
        db,
        restaurant
    )


@router.get(
    "",
    response_model=List[RestaurantResponse]
)
def get_all(
    db: Session = Depends(get_db)
):
    return list_restaurants(db)


@router.get(
    "/{restaurant_id}",
    response_model=RestaurantResponse
)
def get_by_id(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    return get_restaurant(
        db,
        restaurant_id
    )


@router.put(
    "/{restaurant_id}",
    response_model=RestaurantResponse
)
def update(
    restaurant_id: int,
    restaurant_data: RestaurantUpdate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return edit_restaurant(
        db,
        restaurant_id,
        restaurant_data
    )


@router.delete(
    "/{restaurant_id}"
)
def delete(
    restaurant_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return remove_restaurant(
        db,
        restaurant_id
    )
