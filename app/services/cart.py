from sqlalchemy.orm import Session
from fastapi import HTTPException
from ..db.models import Cart, Products, User


def create_cart(db: Session, cart):
    user = db.query(User).filter(User.id == cart.user_id).first()
    if not user:
        raise HTTPException(404, "User does not exist")

    product = db.query(Products).filter(Products.id == cart.product_id).first()
    if not product:
        raise HTTPException(404, "Product not found")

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


def get_all_carts(db: Session):
    return db.query(Cart).all()


def get_cart_by_id(db: Session, id: int):
    cart = db.query(Cart).filter(Cart.id == id).first()
    if not cart:
        raise HTTPException(404, "Cart not found")
    return cart


def update_cart(db: Session, id: int, cart_update):
    db_cart = db.query(Cart).filter(Cart.id == id).first()
    if not db_cart:
        raise HTTPException(404, "Cart not found")

    for key, value in cart_update.model_dump(exclude_unset=True).items():
        if key != "total_price":
            setattr(db_cart, key, value)

    product = db.query(Products).filter(Products.id == db_cart.product_id).first()
    if product:
        db_cart.total_price = product.price * db_cart.quantity

    db.commit()
    db.refresh(db_cart)
    return db_cart


def delete_cart(db: Session, id: int):
    cart = db.query(Cart).filter(Cart.id == id).first()
    if not cart:
        raise HTTPException(404, "Cart not found")

    db.delete(cart)
    db.commit()
    return {"message": "Cart item deleted successfully"}