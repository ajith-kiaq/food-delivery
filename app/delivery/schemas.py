from pydantic import BaseModel, ConfigDict


class DeliveryPartnerCreate(BaseModel):
    full_name: str
    phone: str
    vehicle_number: str


class DeliveryPartnerResponse(BaseModel):
    id: int
    full_name: str
    phone: str
    vehicle_number: str
    status: str

    model_config = ConfigDict(from_attributes=True)


class DeliveryCreate(BaseModel):
    order_id: int
    delivery_partner_id: int


class DeliveryResponse(BaseModel):
    id: int
    order_id: int
    delivery_partner_id: int
    status: str

    model_config = ConfigDict(from_attributes=True)


class DeliveryStatusUpdate(BaseModel):
    status: str
