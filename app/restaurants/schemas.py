from typing import Optional
from pydantic import BaseModel, ConfigDict

class RestaurantCreate(BaseModel):
    name: str
    description: Optional[str] = None
    address: str
    phone: str
    owner_id: int

class RestaurantUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    status: Optional[str] = None

class RestaurantResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    address: str
    phone: str
    owner_id: int
    status: str

    model_config = ConfigDict(from_attributes=True)
