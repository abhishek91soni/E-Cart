from .users import BaseModel, Optional
import uuid
class AddressCreate(BaseModel):
    user_id:uuid.UUID
    country:str
    state:str
    city:str
    pincode:int
    flat:str

class AddressUpdate(BaseModel):
    country:Optional[str]=None
    state:Optional[str]=None
    city:Optional[str]=None
    pincode:Optional[int]=None
    flat:Optional[str]=None

class AddressResponse(BaseModel):
    id:int
    user_id:uuid.UUID
    country:str
    state:str
    city:str
    pincode:int
    flat:str

    class Config:
        from_attributes= True