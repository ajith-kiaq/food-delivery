from sqlalchemy.orm import Session

from app.reviews.models import Review


def create_review(
    db: Session,
    review: Review
):

    db.add(review)

    db.commit()

    db.refresh(review)

    return review


def get_review_by_id(
    db: Session,
    review_id: int
):

    return (
        db.query(Review)
        .filter(
            Review.id == review_id
        )
        .first()
    )


def get_reviews_by_restaurant(
    db: Session,
    restaurant_id: int
):

    return (
        db.query(Review)
        .filter(
            Review.restaurant_id == restaurant_id
        )
        .all()
    )


def update_review(
    db: Session,
    review: Review
):

    db.commit()

    db.refresh(review)

    return review


def delete_review(
    db: Session,
    review: Review
):

    db.delete(review)

    db.commit()
