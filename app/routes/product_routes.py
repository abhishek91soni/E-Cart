from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from ..db.database import get_db
from ..db.schemas.product import ProductCreate, ProductUpdate, ProductResponse
from ..services.product import *

router = APIRouter(prefix="/products", tags=["Products"])


@router.post("/", response_model=ProductResponse)
def create(product: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db, product)


@router.get("/", response_model=List[ProductResponse])
def get_all(db: Session = Depends(get_db)):
    return get_all_products(db)


@router.get("/{id}", response_model=ProductResponse)
def get_by_id(id: int, db: Session = Depends(get_db)):
    return get_product_by_id(db, id)


@router.put("/{id}", response_model=ProductResponse)
def update(id: int, update: ProductUpdate, db: Session = Depends(get_db)):
    return update_product(db, id, update)


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return delete_product(db, id)