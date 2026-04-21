from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..db.schemas.cart import CartCreate, CartUpdate, CartResponse
from ..services.cart import (
    create_cart,
    get_all_carts,
    get_cart_by_id,
    update_cart,
    delete_cart
)
from ..db.database import get_db

router = APIRouter(prefix="/cart", tags=["cart"])


@router.post("/", response_model=CartResponse)
def create(cart: CartCreate, db: Session = Depends(get_db)):
    return create_cart(db, cart)


@router.get("/", response_model=List[CartResponse])
def get_all(db: Session = Depends(get_db)):
    return get_all_carts(db)


@router.get("/{id}", response_model=CartResponse)
def get_one(id: int, db: Session = Depends(get_db)):
    return get_cart_by_id(db, id)


@router.put("/{id}", response_model=CartResponse)
def update(id: int, cart: CartUpdate, db: Session = Depends(get_db)):
    return update_cart(db, id, cart)


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return delete_cart(db, id)