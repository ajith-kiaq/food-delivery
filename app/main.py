from fastapi import FastAPI

from app.database.create_tables import create_tables

from app.users.router import router as user_router
from app.auth.router import router as auth_router
from app.restaurants.router import router as restaurant_router
from app.menu.router import router as menu_router
from app.cart.router import router as cart_router
from app.orders.router import router as order_router
from app.delivery.router import router as delivery_router
from app.payment.router import router as payment_router
from app.reviews.router import router as review_router
from app.admin.router import router as admin_router
from app.kafka.startup import start_kafka_consumer

from app.middleware.logging_middleware import LoggingMiddleware
from app.middleware.request_timer import RequestTimerMiddleware
from app.middleware.exception_handler import global_exception_handler
from app.notifications.router import router as notification_router




app = FastAPI(
    title="Food Delivery Backend",
    version="1.0.0"
)


app.add_middleware(LoggingMiddleware)
app.add_middleware(RequestTimerMiddleware)


app.add_exception_handler(
    Exception,
    global_exception_handler
)

app.include_router(user_router)
app.include_router(auth_router)
app.include_router(restaurant_router)
app.include_router(menu_router)
app.include_router(cart_router)
app.include_router(order_router)
app.include_router(delivery_router)
app.include_router(payment_router)
app.include_router(review_router)
app.include_router(admin_router)
app.include_router(notification_router)



@app.on_event("startup")
def startup():
    create_tables()

    start_kafka_consumer()

@app.get("/")
def home():
    return {
        "message": "Food Delivery Backend is Running Successfully!"
    }