from app.notifications.email import send_email
from app.notifications.sms import send_sms
from app.notifications.push import send_push


def notify_user(
    email: str,
    phone: str,
    subject: str,
    message: str
):
    """
    Send all notifications.
    """

    send_email(
        to_email=email,
        subject=subject,
        message=message
    )

    send_sms(
        phone=phone,
        message=message
    )

    send_push(
        title=subject,
        message=message
    )

    return {
        "success": True,
        "message": "Notifications sent successfully."
    }
