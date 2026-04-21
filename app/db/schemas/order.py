from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid 

class OrderCreate(BaseModel):
    user_id: uuid.UUID
    product_id: int
    quantity: int
    address_id: int


class OrderResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    product_id: int
    total_price: int
    date: datetime
    status: str


    class Config:
        from_attributes = True
