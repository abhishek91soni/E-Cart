from pydantic import BaseModel, EmailStr
from typing import Optional
class UserCreate(BaseModel):
    name: str
    email:EmailStr
    phone:int
    password:str


class UserUpdate(BaseModel):
    name:Optiona[str]=None
    email:Optional[EmailStr]=None
    phone:Optional[str]=None
    password:Optional[str]=None


class UserResponse(BaseModel):
    id: int
    name: str
    email:EmailStr
    phone:int
    
    class Config:
        from_attributes =True
