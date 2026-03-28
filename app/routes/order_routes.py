from fastapi import APIRouter, Depends, HTTPException
from typing import List
from ..db.schemas.order import OrderCreate,OrderResponse
from ..db.models import Order, Products, User
from ..db.database import get_db
from sqlalchemy.orm import Session
import uuid

router = APIRouter(prefix="/order",tags=["order"])

@router.post("/",response_model=OrderResponse)
async def create_order(order:OrderCreate, db:Session=Depends(get_db)):
    user = db.query(User).filter(User.id == order.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="order does not placed because user does not exist.")

    product=db.query(Products).filter(Products.id==order.product_id).first()

    if not product:
        raise HTTPException(status_code=404,detail="Product not found")
    total_price=product.price*order.quantity
    db_order=Order(
        user_id=order.user_id,
        product_id=order.product_id,
        quantity=order.quantity,
        total_price=total_price,
        address_id=order.address_id
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order


@router.get("/{user_id}",response_model=List[OrderResponse])
async def get_order_by_user_id(user_id:uuid.UUID,db:Session=Depends(get_db)):
    return db.query(Order).filter(Order.user_id==user_id).all()

@router.get("/{id}",response_model=OrderResponse)
async def get_order_by_id(id:uuid.UUID,db:Session=Depends(get_db)):
    return db.query(Order).filter(Order.id==id).first()

@router.delete("/{id}")
async def delete_order(id:uuid.UUID,db:Session=Depends(get_db)):
    order=db.query(Order).filter(Order.id==id).first()
    if not order:
        raise HTTPException(status_code=404,detail="Order not found")
    db.delete(order)
    db.commit()
    return {"message":"Order deleted successfully"}

