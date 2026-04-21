from sqlalchemy.orm import Session
from fastapi import HTTPException
from ..db.models import Address, User


def create_address(db: Session, address):
    user = db.query(User).filter(User.id == address.user_id).first()
    if not user:
        raise HTTPException(404, "User does not exist")

    db_address = Address(**address.model_dump())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    return db_address


def get_addresses_by_user(db: Session, user_id):
    return db.query(Address).filter(Address.user_id == user_id).all()


def update_address(db: Session, id: int, update):
    db_address = db.query(Address).filter(Address.id == id).first()
    if not db_address:
        raise HTTPException(404, "Address not found")

    for key, value in update.model_dump(exclude_unset=True).items():
        setattr(db_address, key, value)

    db.commit()
    db.refresh(db_address)
    return db_address


def delete_address(db: Session, id: int):
    db_address = db.query(Address).filter(Address.id == id).first()
    if not db_address:
        raise HTTPException(404, "Address not found")

    db.delete(db_address)
    db.commit()
    return {"message": "Address deleted successfully"}
    