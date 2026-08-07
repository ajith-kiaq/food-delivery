import time
from app.celery_worker import celery_app


@celery_app.task
def send_order_confirmation(order_id: int):
    print(f"Processing Order {order_id}...")

    time.sleep(5)

    print(f"Order {order_id} confirmation sent!")

    return f"Order {order_id} processed successfully."