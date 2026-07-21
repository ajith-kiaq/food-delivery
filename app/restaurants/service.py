from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.restaurants.schemas import (
    RestaurantCreate,
    RestaurantUpdate
)

from app.restaurants.crud import (
    create_restaurant,
    get_all_restaurants,
    get_restaurant_by_id,
    update_restaurant,
    delete_restaurant
)


def add_restaurant(
    db: Session,
    restaurant: RestaurantCreate
):
    return create_restaurant(
        db,
        restaurant
    )


def list_restaurants(
    db: Session
):
    return get_all_restaurants(db)


def get_restaurant(
    db: Session,
    restaurant_id: int
):
    restaurant = get_restaurant_by_id(
        db,
        restaurant_id
    )

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    return restaurant


def edit_restaurant(
    db: Session,
    restaurant_id: int,
    restaurant_data: RestaurantUpdate
):
    restaurant = get_restaurant_by_id(
        db,
        restaurant_id
    )

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    if restaurant_data.name is not None:
        restaurant.name = restaurant_data.name

    if restaurant_data.description is not None:
        restaurant.description = restaurant_data.description

    if restaurant_data.address is not None:
        restaurant.address = restaurant_data.address

    if restaurant_data.phone is not None:
        restaurant.phone = restaurant_data.phone

    if restaurant_data.status is not None:
        restaurant.status = restaurant_data.status

    return update_restaurant(
        db,
        restaurant
    )


def remove_restaurant(
    db: Session,
    restaurant_id: int
):
    restaurant = get_restaurant_by_id(
        db,
        restaurant_id
    )

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    delete_restaurant(
        db,
        restaurant
    )

    return {
        "message": "Restaurant deleted successfully"
    }
