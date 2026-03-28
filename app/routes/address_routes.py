from fastapi import APIRouter, Depends, HTTPException
from typing import List
from ..db.schemas.address import AddressCreate, AddressUpdate, AddressResponse
from ..db.models import Address,User
from ..db.database import get_db
from sqlalchemy.orm import Session
import uuid

router = APIRouter(prefix="/address", tags=["address"])

@router.post("/", response_model=AddressResponse)
def create_address(address: AddressCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == address.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User does not exist")
    db_address = Address(**address.model_dump())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    return db_address

@router.get("/{user_id}", response_model=List[AddressResponse])
def get_addresses_by_user_id(user_id: uuid.UUID, db: Session = Depends(get_db)):
    return db.query(Address).filter(Address.user_id == user_id).all()

@router.patch("/{id}", response_model=AddressResponse)
def update_address(id: int, update: AddressUpdate, db: Session = Depends(get_db)):
    db_address = db.query(Address).filter(Address.id == id).first()
    if not db_address:
        raise HTTPException(status_code=404, detail="Address not found")
    for key, value in update.model_dump(exclude_unset=True).items():
        setattr(db_address, key, value)
    db.commit()
    db.refresh(db_address)
    return db_address

@router.delete("/{id}")
def delete_address(id: int, db: Session = Depends(get_db)):
    db_address = db.query(Address).filter(Address.id == id).first()
    if not db_address:
        raise HTTPException(status_code=404, detail="Address not found")
    db.delete(db_address)
    db.commit()
    return {"message": "Address deleted successfully"}
