from .users import BaseModel, Optional

class CartCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int
    total_price: int


class CartUpdate(BaseModel):
    quantity:Optional[int]=None
    total_price:Optional[int]=None


class CartDelete(BaseModel):
    id:int
    user_id:int
    product_id:int
    quantity:int
    total_price:int

class CartResponse(BaseModel):
    id:int
    user_id:int
    product_id:int
    quantity:int
    total_price:int

    class Config:
        from_attributes =True

