from sqlalchemy.orm import Session
from app.restaurants.models import Restaurant


def create_restaurant(
    db: Session,
    restaurant_data
):
    restaurant = Restaurant(
        name=restaurant_data.name,
        description=restaurant_data.description,
        address=restaurant_data.address,
        phone=restaurant_data.phone,
        owner_id=restaurant_data.owner_id
    )

    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)

    return restaurant


def get_all_restaurants(db: Session):
    return db.query(Restaurant).all()


def get_restaurant_by_id(
    db: Session,
    restaurant_id: int
):
    restaurants = db.query(Restaurant).all()

    print("\n========== RESTAURANTS DEBUG ==========")
    print("Requested Restaurant ID:", restaurant_id)
    print("Total Restaurants Found:", len(restaurants))

    for r in restaurants:
        print(f"Restaurant -> ID={r.id}, Name={r.name}")

    restaurant = (
        db.query(Restaurant)
        .filter(Restaurant.id == restaurant_id)
        .first()
    )

    print("Query Result:", restaurant)
    print("=======================================\n")

    return restaurant


def update_restaurant(
    db: Session,
    restaurant: Restaurant
):
    db.commit()
    db.refresh(restaurant)
    return restaurant


def delete_restaurant(
    db: Session,
    restaurant: Restaurant
):
    db.delete(restaurant)
    db.commit()