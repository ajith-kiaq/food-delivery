def send_sms(phone: str, message: str):
    print("=" * 50)
    print("SMS Notification")
    print(f"To : {phone}")
    print(f"Message : {message}")
    print("=" * 50)

    return {
        "status": "success",
        "message": "SMS sent successfully"
    }
