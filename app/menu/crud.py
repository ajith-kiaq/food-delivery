from sqlalchemy.orm import Session

from app.menu.models import Menu


def create_menu(db: Session, menu_data):
    menu = Menu(
        restaurant_id=menu_data.restaurant_id,
        name=menu_data.name,
        description=menu_data.description,
        price=menu_data.price,
        category=menu_data.category,
        image_url=menu_data.image_url
    )

    db.add(menu)
    db.commit()
    db.refresh(menu)

    return menu


def get_all_menu(db: Session):
    return db.query(Menu).all()


def get_menu_by_id(
    db: Session,
    menu_id: int
):
    return db.query(Menu).filter(Menu.id == menu_id).first()


def get_menu_by_restaurant(
    db: Session,
    restaurant_id: int
):
    return db.query(Menu).filter(
        Menu.restaurant_id == restaurant_id
    ).all()


def update_menu(
    db: Session,
    menu: Menu
):
    db.commit()
    db.refresh(menu)

    return menu


def delete_menu(
    db: Session,
    menu: Menu
):
    db.delete(menu)
    db.commit()



