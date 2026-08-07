from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.dependencies.jwt_bearer import verify_token

from app.menu.schemas import (
    MenuCreate,
    MenuUpdate,
    MenuResponse
)

from app.menu.service import (
    add_menu,
    list_menu,
    get_menu,
    search_menu,
    get_restaurant_menu,
    update_menu_by_id,
    delete_menu_by_id
)

router = APIRouter(
    prefix="/menu",
    tags=["Menu"]
)


@router.post(
    "",
    response_model=MenuResponse
)
def create_menu_api(
    menu: MenuCreate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return add_menu(db, menu)


@router.get(
    "",
    response_model=List[MenuResponse]
)
def get_all_menu(
    db: Session = Depends(get_db)
):
    return list_menu(db)


# ---------------- SEARCH MENU ----------------

@router.get(
    "/search",
    response_model=List[MenuResponse]
)
def search_menu_api(
    name: str,
    db: Session = Depends(get_db)
):
    return search_menu(db, name)


# ---------------------------------------------


@router.get(
    "/restaurant/{restaurant_id}",
    response_model=List[MenuResponse]
)
def get_restaurant_menu_api(
    restaurant_id: int,
    db: Session = Depends(get_db)
):
    return get_restaurant_menu(
        db,
        restaurant_id
    )


@router.get(
    "/{menu_id}",
    response_model=MenuResponse
)
def get_menu_api(
    menu_id: int,
    db: Session = Depends(get_db)
):
    return get_menu(
        db,
        menu_id
    )


@router.put(
    "/{menu_id}",
    response_model=MenuResponse
)
def update_menu_api(
    menu_id: int,
    menu_data: MenuUpdate,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return update_menu_by_id(
        db,
        menu_id,
        menu_data
    )


@router.delete(
    "/{menu_id}"
)
def delete_menu_api(
    menu_id: int,
    db: Session = Depends(get_db),
    email: str = Depends(verify_token)
):
    return delete_menu_by_id(
        db,
        menu_id
    )
