from sqlalchemy.orm import Session
from fastapi import HTTPException
from jose import jwt, JWTError

from app.auth.schemas import (
    LoginRequest,
    RefreshTokenRequest
)

from app.auth.jwt import (
    create_access_token,
    create_refresh_token
)

from app.core.config import (
    SECRET_KEY,
    ALGORITHM
)

from app.core.security import verify_password
from app.users.crud import get_user_by_email


def login_user(
    db: Session,
    login_data: LoginRequest
):
    """
    Authenticate user using email and password.
    Returns access and refresh tokens.
    """

    print("=" * 50)
    print("LOGIN ATTEMPT")
    print("EMAIL ENTERED:", login_data.email)
    print("PASSWORD ENTERED:", login_data.password)

    # Check if email exists
    user = get_user_by_email(
        db,
        login_data.email
    )

    print("USER FOUND:", user)

    if not user:
        print("RESULT: USER NOT FOUND")

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    print("EMAIL IN DATABASE:", user.email)
    print("HASHED PASSWORD:", user.password)

    # Verify password
    is_valid = verify_password(
        login_data.password,
        user.password
    )

    print("PASSWORD VALID:", is_valid)

    if not is_valid:
        print("RESULT: PASSWORD MISMATCH")

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    print("RESULT: LOGIN SUCCESS")

    # Generate Access Token
    access_token = create_access_token(
        {
            "sub": user.email
        }
    )

    # Generate Refresh Token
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
    Generate new Access Token using Refresh Token.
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

        if email is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid refresh token"
            )

        access_token = create_access_token(
            {
                "sub": email
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer"
        }

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired refresh token"
        )