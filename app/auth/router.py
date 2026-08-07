from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db

from app.auth.schemas import (
    LoginRequest,
    RefreshTokenRequest
)

from app.auth.service import (
    login_user,
    refresh_access_token
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/login")
def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    return login_user(
        db,
        login_data
    )


@router.post("/refresh")
def refresh_token(
    refresh_data: RefreshTokenRequest
):
    return refresh_access_token(
        refresh_data
    )