from fastapi import APIRouter,Depends, HTTPException 
from ..db.schemas.product import ProductCreate, ProductUpdate,ProductResponse
from typing import List
from ..db.models import Products
from ..db.database import get_db
from sqlalchemy.orm import Session

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("/", response_model=ProductResponse)
async def create_product(product:ProductCreate,db:Session=Depends(get_db)):
    db_product = Products(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

@router.get("/",response_model=List[ProductResponse])
async def get_all_products(db:Session=Depends(get_db)):
    return db.query(Products).all()

@router.get("/{id}",response_model=ProductResponse)
async def get_product_by_id(id:int,db:Session=Depends(get_db)):
    return db.query(Products).filter(Products.id==id).first()

@router.put("/{id}",response_model=ProductResponse)
async def update_product(id:int,update:ProductUpdate,db:Session=Depends(get_db)):
    product=db.query(Products).filter(Products.id==id).first()
    if not product:
        raise HTTPException(status_code=400, detail="Product not found")
    for key,value in update.dict().items():
        if value is not None:
            setattr(product,key,value)
        db.commit()
    db.refresh(product)
    return product

@router.delete("/{id}")
async def delete_product(id:int,db:Session=Depends(get_db)):
    product=db.query(Products).filter(Products.id==id).first()
    if not product:
        raise HTTPException(status_code=400, detail="Product not found")
    db.delete(product)
    db.commit()
    return {"message":"Product deleted successfully"}

