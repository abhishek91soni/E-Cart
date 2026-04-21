from pydantic import BaseModel, Field
from typing import Optional
import uuid

class AddressCreate(BaseModel):
    user_id: uuid.UUID
    country: str
    state: str
    city: str
    pincode: int = Field(..., ge=100000, le=999999, description="Pincode must be exactly 6 digits")
    flat: str

class AddressUpdate(BaseModel):
    country: Optional[str] = None
    state: Optional[str] = None
    city: Optional[str] = None
    pincode: Optional[int] = Field(None, ge=100000, le=999999, description="Pincode must be exactly 6 digits")
    flat: Optional[str] = None

class AddressResponse(BaseModel):
    id: int
    user_id: uuid.UUID
    country: str
    state: str
    city: str
    pincode: int
    flat: str

    class Config:
        from_attributes = True