from app.notifications.email_service import send_email
from app.notifications.sms_service import send_sms


def send_email_notification(db, order_id: int):
    return send_email(
        "customer@example.com",
        f"Order #{order_id}",
        f"Your order #{order_id} has been placed successfully."
    )


def send_sms_notification(db, order_id: int):
    return send_sms(
        "+919999999999",
        f"Your order #{order_id} has been placed successfully."
    )
