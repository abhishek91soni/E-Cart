from datetime import datetime
from .database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Uuid
from sqlalchemy.orm import relationship
from fastapi_users_db_sqlalchemy import SQLAlchemyBaseUserTable
import uuid

class User(SQLAlchemyBaseUserTable[uuid.UUID], Base):
    __tablename__ = "users"
    id = Column(Uuid, primary_key=True, index=True, default=uuid.uuid4)
    email = Column(String,unique = True, index=True, nullable=False)
    name = Column(String, index=True, nullable=False)
    phone = Column(String, nullable=True)
    hashed_password = Column(String, nullable=False)

class Products(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True, )
    name = Column(String, index=True, nullable=False)
    description = Column(String, index=True, nullable=False)
    price = Column(Integer, nullable=False)
    image_url = Column(String, nullable=False) 
    rating = Column(Integer, nullable=False)

    # One Product :> Cart rows, Order rows
    products_cart = relationship("Cart", back_populates="product")
    products_orders = relationship("Order", back_populates="product")


class Cart(Base):
    __tablename__ = "cart"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Uuid, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, nullable=False)
    total_price = Column(Integer, nullable=False)

    product = relationship("Products", back_populates="products_cart")


class Order(Base):
    __tablename__ = "orders"
    id = Column(Uuid, primary_key=True, index=True, default=uuid.uuid4)
    user_id = Column(Uuid, ForeignKey("users.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, nullable=False)
    total_price = Column(Integer, nullable=False)
    date = Column(DateTime, nullable=False, default=datetime.utcnow)
    status = Column(String, nullable=False, default="Pending")
    address_id = Column(Integer,ForeignKey("address.id"))


    product = relationship("Products", back_populates="products_orders")
    address = relationship("Address", back_populates="orders")

class Address(Base):
    __tablename__ = "address"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Uuid, ForeignKey("users.id"))
    country = Column(String, nullable=False)
    state = Column(String, nullable=False)
    city = Column(String, nullable=False)
    pincode = Column(Integer, nullable=False)
    flat = Column(String, nullable=False)

    orders= relationship("Order",back_populates="address")

