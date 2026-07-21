import logging

logger = logging.getLogger("food-delivery")


def send_email(
    to_email: str,
    subject: str,
    message: str
):
    """
    Simulate sending an email.
    Replace this with SMTP later.
    """

    logger.info("=" * 60)
    logger.info("EMAIL NOTIFICATION")
    logger.info(f"To      : {to_email}")
    logger.info(f"Subject : {subject}")
    logger.info(f"Message : {message}")
    logger.info("=" * 60)

    return True
