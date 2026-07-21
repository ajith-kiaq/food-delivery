from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.reviews.models import Review
from app.reviews.schemas import (
    ReviewCreate,
    ReviewUpdate
)

from app.reviews.crud import (
    create_review,
    get_review_by_id,
    get_reviews_by_restaurant,
    update_review,
    delete_review
)

from app.users.crud import get_user_by_email
from app.restaurants.crud import get_restaurant_by_id


def add_review(
    db: Session,
    email: str,
    review_data: ReviewCreate
):
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    restaurant = get_restaurant_by_id(
        db,
        review_data.restaurant_id
    )

    if not restaurant:
        raise HTTPException(
            status_code=404,
            detail="Restaurant not found"
        )

    review = Review(
        user_id=user.id,
        restaurant_id=review_data.restaurant_id,
        rating=review_data.rating,
        comment=review_data.comment
    )

    return create_review(
        db,
        review
    )


def list_reviews(
    db: Session,
    restaurant_id: int
):
    return get_reviews_by_restaurant(
        db,
        restaurant_id
    )


def edit_review(
    db: Session,
    review_id: int,
    review_data: ReviewUpdate,
    email: str
):
    review = get_review_by_id(
        db,
        review_id
    )

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    user = get_user_by_email(
        db,
        email
    )

    if review.user_id != user.id:
        raise HTTPException(
            status_code=403,
            detail="You can only update your own review"
        )

    if review_data.rating is not None:
        review.rating = review_data.rating

    if review_data.comment is not None:
        review.comment = review_data.comment

    return update_review(
        db,
        review
    )


def remove_review(
    db: Session,
    review_id: int,
    email: str
):
    review = get_review_by_id(
        db,
        review_id
    )

    if not review:
        raise HTTPException(
            status_code=404,
            detail="Review not found"
        )

    user = get_user_by_email(
        db,
        email
    )

    if review.user_id != user.id:
        raise HTTPException(
            status_code=403,
            detail="You can only delete your own review"
        )

    delete_review(
        db,
        review
    )

    return {
        "message": "Review deleted successfully"
    }
