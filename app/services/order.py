from sqlalchemy.orm import Session
from fastapi import HTTPException
from ..db.models import Order, Products, User


def create_order(db: Session, order):
    user = db.query(User).filter(User.id == order.user_id).first()
    if not user:
        raise HTTPException(404, "User not found")

    product = db.query(Products).filter(Products.id == order.product_id).first()
    if not product:
        raise HTTPException(404, "Product not found")

    total_price = product.price * order.quantity

    db_order = Order(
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


def get_orders_by_user(db: Session, user_id):
    return db.query(Order).filter(Order.user_id == user_id).all()


def get_order_by_id(db: Session, id):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(404, "Order not found")
    return order


def delete_order(db: Session, id):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(404, "Order not found")

    db.delete(order)
    db.commit()
    return {"message": "Order deleted successfully"}