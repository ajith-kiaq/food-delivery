from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class ReviewCreate(BaseModel):
    restaurant_id: int
    rating:        int           = Field(ge=1, le=5)
    comment:       Optional[str] = None


class ReviewUpdate(BaseModel):
    rating:  Optional[int] = Field(default=None, ge=1, le=5)
    comment: Optional[str] = None


class ReviewResponse(BaseModel):
    id:            int
    user_id:       int
    restaurant_id: int
    rating:        int
    comment:       Optional[str]
    created_at:    datetime

    class Config:
        from_attributes = True


