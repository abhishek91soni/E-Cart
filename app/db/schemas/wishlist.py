from .users import BaseModel, Optional

class WishlistCreate(BaseModel):
    user_id:int
    product_id:int

class WishlistUpdate(BaseModel):
    user_id:Optional[int]=None
    product_id:Optional[int]=None

class WishlistResponse(BaseModel):
    id:int
    user_id:int
    product_id:int

    class Config:
        from_attributes = True