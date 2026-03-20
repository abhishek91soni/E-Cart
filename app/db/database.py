from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

URL = "sqlite:///./e-cart.db"
engine = create_engine(URL, connect_args={"check_same_thread": False})

session = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
