from celery import Celery
from app.core.config import REDIS_HOST, REDIS_PORT

celery_app = Celery(
    "food_delivery",
    broker=f"redis://{REDIS_HOST}:{REDIS_PORT}/0",
    backend=f"redis://{REDIS_HOST}:{REDIS_PORT}/0",
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Kolkata",
    enable_utc=False,
)

# Import task module so Celery registers all tasks
import app.tasks