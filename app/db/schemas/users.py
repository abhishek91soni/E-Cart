from pydantic import BaseModel, EmailStr
import uuid

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone: str

class UserUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None
    phone: str | None = None

class UserResponse(BaseModel):
    id: uuid.UUID
    name: str
    email: EmailStr
    phone: str | None = None

    class Config:
        from_attributes = True