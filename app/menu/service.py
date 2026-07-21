from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.menu.schemas import (
    MenuCreate,
    MenuUpdate
)

from app.menu.crud import (
    create_menu,
    get_all_menu,
    get_menu_by_id,
    get_menu_by_restaurant,
    update_menu,
    delete_menu
)


def add_menu(
    db: Session,
    menu_data: MenuCreate
):
    return create_menu(db, menu_data)


def list_menu(
    db: Session
):
    return get_all_menu(db)


def get_menu(
    db: Session,
    menu_id: int
):
    menu = get_menu_by_id(db, menu_id)

    if not menu:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    return menu


def get_restaurant_menu(
    db: Session,
    restaurant_id: int
):
    return get_menu_by_restaurant(
        db,
        restaurant_id
    )


def update_menu_by_id(
    db: Session,
    menu_id: int,
    menu_data: MenuUpdate
):
    menu = get_menu_by_id(
        db,
        menu_id
    )

    if not menu:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    if menu_data.name is not None:
        menu.name = menu_data.name

    if menu_data.description is not None:
        menu.description = menu_data.description

    if menu_data.price is not None:
        menu.price = menu_data.price

    if menu_data.category is not None:
        menu.category = menu_data.category

    if menu_data.image_url is not None:
        menu.image_url = menu_data.image_url

    if menu_data.status is not None:
        menu.status = menu_data.status

    return update_menu(
        db,
        menu
    )


def delete_menu_by_id(
    db: Session,
    menu_id: int
):
    menu = get_menu_by_id(
        db,
        menu_id
    )

    if not menu:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    delete_menu(
        db,
        menu
    )

    return {
        "message": "Menu item deleted successfully"
    }
