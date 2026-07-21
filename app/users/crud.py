from sqlalchemy.orm import Session

from app.models.user import User


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()


def get_all_users(db: Session):
    return db.query(User).all()


def create_user(
    db: Session,
    full_name: str,
    email: str,
    phone: str,
    password: str,
    role_id: int
):
    user = User(
        full_name=full_name,
        email=email,
        phone=phone,
        password=password,
        role_id=role_id
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def update_user(db: Session, user: User):
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user: User):
    db.delete(user)
    db.commit()

def change_password(db: Session, user: User):
    db.commit()
    db.refresh(user)
    return user