from pydantic import BaseModel
from typing import Optional
import uuid
class CartCreate(BaseModel):
    user_id: uuid.UUID
    product_id: int
    quantity: int


class CartUpdate(BaseModel):
    quantity:Optional[int]=None


class CartDelete(BaseModel):
    id:int
    user_id:uuid.UUID
    product_id:int
    quantity:int
    total_price:int

class CartResponse(BaseModel):
    id:int
    user_id:uuid.UUID
    product_id:int
    quantity:int
    total_price:int

    class Config:
        from_attributes =True

