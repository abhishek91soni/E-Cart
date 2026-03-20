from .users import BaseModel, Optional
from datetime import datetime

class OrderCreate(BaseModel):
    user_id: int
    product_id: int
    total_price: int


class OrderResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    total_price: int
    date: datetime
    status: str

    class Config:
        from_attributes = True
