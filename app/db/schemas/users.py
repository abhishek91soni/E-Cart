from fastapi_users import schemas
from typing import Optional

class UserCreate(schemas.BaseUserCreate):
    name: str
    phone: int

class UserUpdate(schemas.BaseUserUpdate):
    name: Optional[str]=None
    phone: Optional[int]=None

class UserRead(schemas.BaseUser[int]):
    name: str
    phone: int

    class Config:
        from_attributes = True
