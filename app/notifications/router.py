from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.notifications.service import (
    send_email_notification,
    send_sms_notification
)

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)


@router.post("/email/{order_id}")
def email_notification(
    order_id: int,
    db: Session = Depends(get_db)
):
    return send_email_notification(db, order_id)


@router.post("/sms/{order_id}")
def sms_notification(
    order_id: int,
    db: Session = Depends(get_db)
):
    return send_sms_notification(db, order_id)
