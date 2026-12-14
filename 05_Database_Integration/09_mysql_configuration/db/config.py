from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from fastapi import Depends
from typing import AsyncGenerator, Annotated
from sqlalchemy.ext.asyncio import AsyncAttrs
from decouple import config
from dotenv import load_dotenv
from sqlalchemy import URL


load_dotenv()

from decouple import config

DB_USER = config("DB_USER")
DB_PASS = config("DB_PASS", default="")
DB_NAME = config("DB_NAME")
DB_HOST = config("DB_HOST", default="localhost")
DB_PORT = config("DB_PORT", default=3306, cast=int)

DATABASE_URL = URL.create(
    drivername="mysql+aiomysql",
    username=DB_USER,
    password=DB_PASS,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)
engine = create_async_engine(
    DATABASE_URL,
    echo=True
)

async_session = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)

class Base(AsyncAttrs, DeclarativeBase):
    pass


async def get_session()-> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_session)]

