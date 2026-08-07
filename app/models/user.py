from sqlalchemy import Column, Integer, String, ForeignKey
from app.database.connection import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    phone = Column(String(20), unique=True)

    password = Column(String(255), nullable=False)

    role_id = Column(Integer, ForeignKey("roles.id"))

    status = Column(String(20), default="ACTIVE")





from app.database.connection import engine, Base

from app.models.role import Role
from app.models.user import User


def create_tables():
    Base.metadata.create_all(bind=engine)




