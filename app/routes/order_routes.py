from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
import uuid

from ..db.schemas.order import OrderCreate, OrderResponse
from ..services.order import (
    create_order,
    get_orders_by_user,
    get_order_by_id,
    delete_order
)
from ..db.database import get_db

router = APIRouter(prefix="/order", tags=["order"])


@router.post("/", response_model=OrderResponse)
def create(order: OrderCreate, db: Session = Depends(get_db)):
    return create_order(db, order)


# 🔥 FIX: changed route (avoid conflict)
@router.get("/user/{user_id}", response_model=List[OrderResponse])
def get_by_user(user_id: uuid.UUID, db: Session = Depends(get_db)):
    return get_orders_by_user(db, user_id)


@router.get("/{id}", response_model=OrderResponse)
def get_one(id: uuid.UUID, db: Session = Depends(get_db)):
    return get_order_by_id(db, id)


@router.delete("/{id}")
def delete(id: uuid.UUID, db: Session = Depends(get_db)):
    return delete_order(db, id)
