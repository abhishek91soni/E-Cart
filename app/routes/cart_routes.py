from fastapi import APIRouter,Depends,HTTPException
from ..db.schemas.cart import CartCreate,CartUpdate,CartResponse
from typing import List
from ..db.models import Cart, Products,User
router = APIRouter(prefix="/cart",tags=["cart"])
from ..db.database import get_db
from sqlalchemy.orm import Session

@router.post("/",response_model=CartResponse)
async def create_cart(cart:CartCreate,db:Session=Depends(get_db)):

    user = db.query(User).filter(User.id == cart.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User does not exist")
    
    product = db.query(Products).filter(Products.id == cart.product_id).first() 
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    total_price = product.price * cart.quantity
    db_cart = Cart(
        user_id=cart.user_id,
        product_id=cart.product_id,
        quantity=cart.quantity,
        total_price=total_price
    )
    db.add(db_cart)
    db.commit()
    db.refresh(db_cart)
    return db_cart

@router.get("/",response_model=List[CartResponse])
async def get_all_carts(db:Session=Depends(get_db)):
    carts= db.query(Cart).all()
    return carts

@router.get("/{id}",response_model=CartResponse)
async def get_cart_by_id(id:int,db:Session=Depends(get_db)):
    cart=db.query(Cart).filter(Cart.id==id).first()
    if not cart:
        raise HTTPException(status_code=404,detail="Cart not found")
    return cart

@router.put("/{id}",response_model=CartResponse)
async def update_cart(id:int,cart:CartUpdate,db:Session=Depends(get_db)):
    db_cart=db.query(Cart).filter(Cart.id==id).first()
    if not db_cart:
        raise HTTPException(status_code=404,detail="Cart not found")
    
    # Update fields from the request
    for key,value in cart.model_dump(exclude_unset=True).items():
        if key != "total_price": # We recalculate this
            setattr(db_cart,key,value)
    
    # Recalculate total_price
    product = db.query(Products).filter(Products.id == db_cart.product_id).first()
    if product:
        db_cart.total_price = product.price * db_cart.quantity
    
    db.commit()
    db.refresh(db_cart)
    return db_cart


@router.delete("/{id}")
async def delete_cart(id:int,db:Session=Depends(get_db)):
    cart=db.query(Cart).filter(Cart.id==id).first()
    if not cart:
        raise HTTPException(status_code=404,detail="Cart not found")
    db.delete(cart)
    db.commit()
    return {"message":"Cart item deleted successfully"}
