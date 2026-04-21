from sqlalchemy.orm import Session
from fastapi import HTTPException
from ..db.models import Products

def create_product(db: Session, product):
    db_product = Products(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


def get_all_products(db: Session):
    return db.query(Products).all()


def get_product_by_id(db: Session, id: int):
    product = db.query(Products).filter(Products.id == id).first()
    if not product:
        raise HTTPException(404, "Product not found")
    return product


def update_product(db: Session, id: int, update):
    product = db.query(Products).filter(Products.id == id).first()
    if not product:
        raise HTTPException(404, "Product not found")

    for key, value in update.model_dump(exclude_unset=True).items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)
    return product


def delete_product(db: Session, id: int):
    product = db.query(Products).filter(Products.id == id).first()
    if not product:
        raise HTTPException(404, "Product not found")

    db.delete(product)
    db.commit()
    return {"message": "Product deleted successfully"}