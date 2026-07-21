from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password
)

from app.users.schemas import (
    UserRegister,
    UserUpdate,
    ChangePassword,
    ForgotPasswordRequest,
    ResetPasswordRequest
)

from app.users.crud import (
    get_user_by_email,
    create_user,
    get_all_users,
    get_user_by_id,
    update_user,
    delete_user,
    change_password
)


def register_user(db: Session, user: UserRegister):
    existing_user = get_user_by_email(db, user.email)

    if existing_user:
        return {
            "message": "Email already registered"
        }

    hashed_password = hash_password(user.password)

    create_user(
        db=db,
        full_name=user.full_name,
        email=user.email,
        phone=user.phone,
        password=hashed_password,
        role_id=user.role_id
    )

    return {
        "message": "User Registered Successfully"
    }


def get_current_user(db: Session, email: str):
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "phone": user.phone,
        "role_id": user.role_id,
        "status": user.status
    }


def list_users(db: Session):
    return get_all_users(db)

def get_user_by_user_id(db: Session, user_id: int):

    user = get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user

def update_user_by_id(
    db: Session,
    user_id: int,
    user_data: UserUpdate
):
    """
    Update an existing user.
    """

    user = get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user_data.full_name is not None:
        user.full_name = user_data.full_name

    if user_data.phone is not None:
        user.phone = user_data.phone

    if user_data.role_id is not None:
        user.role_id = user_data.role_id

    if user_data.status is not None:
        user.status = user_data.status

    return update_user(db, user)

def delete_user_by_id(
    db: Session,
    user_id: int
):
    """
    Delete a user by ID.
    """

    user = get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    delete_user(db, user)

    return {
        "message": "User deleted successfully"
    }

def change_user_password(
    db: Session,
    email: str,
    password_data: ChangePassword
):
    """
    Change the password of the logged-in user.
    """

    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not verify_password(
        password_data.current_password,
        user.password
    ):
        raise HTTPException(
            status_code=400,
            detail="Current password is incorrect"
        )

    user.password = hash_password(
        password_data.new_password
    )

    change_password(db, user)

    return {
        "message": "Password changed successfully"
    }

def forgot_password(db: Session, email: str):
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "User verified. You can now reset the password."
    }


def reset_password(
    db: Session,
    email: str,
    new_password: str
):
    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.password = hash_password(new_password)

    update_user(db, user)

    return {
        "message": "Password reset successfully"
    }

def forgot_password(
    db: Session,
    email: str
):
    """
    Verify whether the user exists.
    """

    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "message": "User verified. You can reset your password."
    }


def reset_password(
    db: Session,
    email: str,
    new_password: str
):
    """
    Reset the user's password.
    """

    user = get_user_by_email(db, email)

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.password = hash_password(new_password)

    update_user(db, user)

    return {
        "message": "Password reset successfully"
    }