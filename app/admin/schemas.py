from pydantic import BaseModel


class DashboardResponse(BaseModel):
    total_users:             int
    total_restaurants:       int
    total_orders:            int
    total_payments:          int
    total_delivery_partners: int
    total_reviews:           int
