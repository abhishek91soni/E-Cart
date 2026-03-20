from .users import BaseModel, Optional

class AddressCreate(BaseModel):
    user_id:int
    country:str
    state:str
    city:str
    pincode:int
    flat:str
    


class AddressUpdate(BaseModel):
    country:Optional[str]=None
    state:Optional[str]=None
    city:Optional[str]=None
    pincode:Optional[str]=None
    flat:Optional[str]=None

class AddressResponse(BaseModel):
    id:int
    user_id:int
    country:str
    state:str
    city:str
    pincode:int
    flat:str

    class Config:
        from_attributes= True