import json
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.redis.connection import redis_client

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
    new_restaurant = create_restaurant(
        db,
        restaurant
    )

    # Clear Redis cache
    redis_client.delete("restaurants")

    return new_restaurant


def list_restaurants(
    db: Session
):
    # Check Redis cache
    cache = redis_client.get("restaurants")

    if cache:
        print("Loaded Restaurants from Redis")
        return json.loads(cache)

    # Load from PostgreSQL
    restaurants = get_all_restaurants(db)

    restaurant_list = []

    for restaurant in restaurants:
        restaurant_list.append(
            {
                "id": restaurant.id,
                "name": restaurant.name,
                "description": restaurant.description,
                "address": restaurant.address,
                "phone": restaurant.phone,
                "owner_id": restaurant.owner_id,
                "status": restaurant.status
            }
        )

    # Store in Redis for 60 seconds
    redis_client.set(
        "restaurants",
        json.dumps(restaurant_list),
        ex=60
    )

    print("Loaded Restaurants from PostgreSQL")

    return restaurant_list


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

    updated_restaurant = update_restaurant(
        db,
        restaurant
    )

    # Clear Redis cache
    redis_client.delete("restaurants")

    return updated_restaurant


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

    # Clear Redis cache
    redis_client.delete("restaurants")

    return {
        "message": "Restaurant deleted successfully"
    }