from pydantic import BaseModel
from typing import  Optional

class ProductCreate(BaseModel):
    name: str
    description: str
    price: int
    image_url: str
    rating: int

class ProductUpdate(BaseModel):
    name: Optional[str]=None
    description:Optional[str]=None
    price:Optional[int]=None
    image_url:Optional[str]=None
    rating:Optional[int]=None


class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: int
    image_url: str
    rating: int

    class Config:
        from_attributes = True
