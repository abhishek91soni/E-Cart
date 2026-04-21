from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
import uuid

from ..db.schemas.address import AddressCreate, AddressUpdate, AddressResponse
from ..services.address import (
    create_address,
    get_addresses_by_user,
    update_address,
    delete_address
)
from ..db.database import get_db

router = APIRouter(prefix="/address", tags=["address"])


@router.post("/", response_model=AddressResponse)
def create(address: AddressCreate, db: Session = Depends(get_db)):
    return create_address(db, address)


@router.get("/user/{user_id}", response_model=List[AddressResponse])
def get_by_user(user_id: uuid.UUID, db: Session = Depends(get_db)):
    return get_addresses_by_user(db, user_id)


@router.patch("/{id}", response_model=AddressResponse)
def update(id: int, update: AddressUpdate, db: Session = Depends(get_db)):
    return update_address(db, id, update)


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return delete_address(db, id)

