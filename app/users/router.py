from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.dependencies.jwt_bearer import verify_token
from app.users.schemas import UserRegister
from app.users.service import register_user, get_current_user
from typing import List

from app.users.schemas import (
    UserRegister,
    UserResponse,
    UserUpdate,
    ChangePassword,
    ForgotPasswordRequest,
    ResetPasswordRequest
)

from app.users.service import (
    register_user,
    get_current_user,
    list_users,
    get_user_by_user_id,
    update_user_by_id,
    delete_user_by_id,
    change_user_password,
    forgot_password,
    reset_password
)

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post("/register")
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):
    return register_user(db, user)


@router.get("/me")
def get_my_profile(
    email: str = Depends(verify_token),
    db: Session = Depends(get_db)
):
    return get_current_user(db, email)

@router.get("",
    response_model=List[UserResponse]
)
def get_users(
    db:Session = Depends(get_db),
    email: str = Depends(verify_token)
):

    return list_users(db)

@router.get(
    "/{user_id}",
    response_model=UserResponse
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return get_user_by_user_id(db, user_id)

@router.put(
    "/{user_id}",
    response_model=UserResponse
)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return update_user_by_id(
        db,
        user_id,
        user_data
    )

@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return delete_user_by_id(db, user_id)

@router.post("/change-password")
def change_password(
    password_data: ChangePassword,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return change_user_password(
        db,
        email,
        password_data
    )

@router.post("/forgot-password")
def forgot_password_api(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):
    return forgot_password(db, request.email)


@router.post("/reset-password")
def reset_password_api(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    return reset_password(
        db,
        request.email,
        request.new_password
    )

@router.post("/forgot-password")
def forgot_password_api(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db)
):
    return forgot_password(
        db,
        request.email
    )


@router.post("/reset-password")
def reset_password_api(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db)
):
    return reset_password(
        db,
        request.email,
        request.new_password
    )