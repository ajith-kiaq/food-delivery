from sqlalchemy.orm import Session

from app.cart.models import Cart


def add_to_cart(
    db: Session,
    user_id: int,
    menu_id: int,
    quantity: int
):
    cart = Cart(
        user_id=user_id,
        menu_id=menu_id,
        quantity=quantity
    )

    db.add(cart)
    db.commit()
    db.refresh(cart)

    return cart


def get_cart_by_user(
    db: Session,
    user_id: int
):
    return (
        db.query(Cart)
        .filter(Cart.user_id == user_id)
        .all()
    )


def get_cart_item(
    db: Session,
    cart_id: int
):
    return (
        db.query(Cart)
        .filter(Cart.id == cart_id)
        .first()
    )


def update_cart(
    db: Session,
    cart: Cart
):
    db.commit()
    db.refresh(cart)
    return cart


def delete_cart_item(
    db: Session,
    cart: Cart
):
    db.delete(cart)
    db.commit()


def clear_cart(
    db: Session,
    user_id: int
):
    db.query(Cart).filter(
        Cart.user_id == user_id
    ).delete()

    db.commit()