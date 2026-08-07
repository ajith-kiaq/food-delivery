from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.menu.models import Menu
from app.menu.schemas import MenuCreate, MenuUpdate


def add_menu(db: Session, menu: MenuCreate):
    new_menu = Menu(
        restaurant_id=menu.restaurant_id,
        name=menu.name,
        description=menu.description,
        price=menu.price,
        category=menu.category,
        is_available=menu.is_available
    )

    db.add(new_menu)
    db.commit()
    db.refresh(new_menu)

    return new_menu


def list_menu(db: Session):
    return db.query(Menu).all()


def get_menu(db: Session, menu_id: int):
    menu = db.query(Menu).filter(Menu.id == menu_id).first()

    if not menu:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    return menu


def search_menu(db: Session, name: str):
    return (
        db.query(Menu)
        .filter(Menu.name.ilike(f"%{name}%"))
        .all()
    )


def get_restaurant_menu(db: Session, restaurant_id: int):
    return (
        db.query(Menu)
        .filter(Menu.restaurant_id == restaurant_id)
        .all()
    )


def update_menu_by_id(
    db: Session,
    menu_id: int,
    menu_data: MenuUpdate
):
    menu = db.query(Menu).filter(Menu.id == menu_id).first()

    if not menu:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    for key, value in menu_data.model_dump(exclude_unset=True).items():
        setattr(menu, key, value)

    db.commit()
    db.refresh(menu)

    return menu


def delete_menu_by_id(
    db: Session,
    menu_id: int
):
    menu = db.query(Menu).filter(Menu.id == menu_id).first()

    if not menu:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    db.delete(menu)
    db.commit()

    return {
        "success": True,
        "message": "Menu deleted successfully"
    }