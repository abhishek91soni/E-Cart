from pydantic import BaseModel, Field
from typing import Optional

class ProductCreate(BaseModel):
    name: str
    description: str
    price: int = Field(..., ge=0, description="Price must not be negative")
    image_url: str
    rating: int = Field(..., ge=1, le=5, description="Rating must be between 1 and 5")

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[int] = Field(None, ge=0, description="Price must not be negative")
    image_url: Optional[str] = None
    rating: Optional[int] = Field(None, ge=1, le=5, description="Rating must be between 1 and 5")

class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: int
    image_url: str
    rating: int

    class Config:
        from_attributes = True
