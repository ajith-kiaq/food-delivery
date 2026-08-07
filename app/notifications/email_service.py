import os
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")


def send_email(
    to_email: str,
    subject: str,
    message: str
):
    try:
        email = EmailMessage()
        email["From"] = EMAIL_ADDRESS
        email["To"] = to_email
        email["Subject"] = subject
        email.set_content(message)

        with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(email)

        return {
            "status": "success",
            "message": "Email sent successfully"
        }

    except Exception as e:
        return {
            "status": "failed",
            "message": str(e)
        }