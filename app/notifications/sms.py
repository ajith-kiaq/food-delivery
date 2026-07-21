import logging

logger = logging.getLogger("food-delivery")


def send_sms(
    phone: str,
    message: str
):
    """
    Simulate sending an SMS.
    Replace this with Twilio later.
    """

    logger.info("=" * 60)
    logger.info("SMS NOTIFICATION")
    logger.info(f"Phone   : {phone}")
    logger.info(f"Message : {message}")
    logger.info("=" * 60)

    return True
