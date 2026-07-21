from sqlalchemy.orm import Session
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from jose import jwt, JWTError

from app.auth.schemas import RefreshTokenRequest
from app.auth.jwt import (
    create_access_token,
    create_refresh_token
)
from app.core.config import SECRET_KEY, ALGORITHM
from app.core.security import verify_password
from app.users.crud import get_user_by_email


def login_user(
    db: Session,
    form_data: OAuth2PasswordRequestForm
):
    """
    Authenticate user and return JWT tokens.
    """

    user = get_user_by_email(db, form_data.username)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        form_data.password,
        user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        {
            "sub": user.email
        }
    )

    refresh_token = create_refresh_token(
        {
            "sub": user.email
        }
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


def refresh_access_token(
    refresh_data: RefreshTokenRequest
):
    """
    Generate a new access token using a refresh token.
    """

    try:
        payload = jwt.decode(
            refresh_data.refresh_token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        if payload.get("type") != "refresh":
            raise HTTPException(
                status_code=401,
                detail="Invalid refresh token"
            )

        email = payload.get("sub")

        new_access_token = create_access_token(
            {
                "sub": email
            }
        )

        return {
            "access_token": new_access_token,
            "token_type": "bearer"
        }

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired refresh token"
        )