import logging

logger = logging.getLogger("food-delivery")


def send_push(
    title: str,
    message: str
):
    """
    Simulate sending a push notification.
    Replace this with Firebase later.
    """

    logger.info("=" * 60)
    logger.info("PUSH NOTIFICATION")
    logger.info(f"Title   : {title}")
    logger.info(f"Message : {message}")
    logger.info("=" * 60)

    return True
