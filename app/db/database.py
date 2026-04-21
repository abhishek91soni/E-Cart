from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
        
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine

URL = "sqlite:///./e-cart.db"
engine = create_engine(URL, connect_args={"check_same_thread": False})

session = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

ASYNC_URL = "sqlite+aiosqlite:///./e-cart.db"
async_engine = create_async_engine(ASYNC_URL, connect_args={"check_same_thread": False})
async_session_maker = sessionmaker(
    async_engine, class_=AsyncSession, expire_on_commit=False
)

Base = declarative_base()

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

async def get_async_db():
    async with async_session_maker() as session:
        yield session
