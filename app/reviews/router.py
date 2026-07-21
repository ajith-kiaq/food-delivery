from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.dependencies.jwt_bearer import verify_token

from app.reviews.schemas import (
    ReviewCreate,
    ReviewUpdate,
    ReviewResponse
)

from app.reviews.service import (
    add_review,
    list_reviews,
    edit_review,
    remove_review
)

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews"]
)


@router.post(
    "",
    response_model=ReviewResponse
)
def create_review(
    review: ReviewCreate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return add_review(
        db,
        email,
        review
    )


@router.get(
    "/restaurant/{restaurant_id}",
    response_model=List[ReviewResponse]
)
def get_reviews(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    return list_reviews(
        db,
        restaurant_id
    )


@router.put(
    "/{review_id}",
    response_model=ReviewResponse
)
def update_review(
    review_id: int,
    review: ReviewUpdate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return edit_review(
        db,
        review_id,
        review,
        email
    )


@router.delete("/{review_id}")
def delete_review(
    review_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return remove_review(
        db,
        review_id,
        email
    )
