import json

from kafka import KafkaConsumer

from app.database.connection import SessionLocal
from app.notifications.service import (
    send_email_notification,
    send_sms_notification
)


def consume_events():
    consumer = KafkaConsumer(
        "order_created",
        bootstrap_servers="kafka:9092",
        auto_offset_reset="earliest",
        group_id="food_delivery_group_v2",
        value_deserializer=lambda m: json.loads(m.decode("utf-8"))
    )

    print("Kafka Consumer Started...")

    for message in consumer:
        print("Received Event:")
        print(message.value)

        order = message.value

        db = SessionLocal()

        try:
            order_id = order.get("order_id")

            send_email_notification(db, order_id)
            send_sms_notification(db, order_id)

            print(f"Notifications sent for Order #{order_id}")

        finally:
            db.close()