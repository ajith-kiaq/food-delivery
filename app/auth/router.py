from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.auth.schemas import RefreshTokenRequest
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
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    return login_user(db, form_data)


@router.post("/refresh")
def refresh_token(
    refresh_data: RefreshTokenRequest
):
    return refresh_access_token(refresh_data)