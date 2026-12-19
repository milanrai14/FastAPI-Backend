"""
Async database dependencies allow FastAPI to automatically create and provide database sessions to API endpoints.

Instead of creating a database session manually inside every endpoint, we use FastAPI's Depends().
"""

from typing import AsyncGenerator
from fastapi import Depends, FastAPI
from sqlalchemy.ext.asyncio import AsyncSession

from database import AsyncSessionLocal

app = FastAPI()


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session


@app.get("/users")
async def get_users(
    db: AsyncSession = Depends(get_db)
):
    from sqlalchemy import select
    from models import User

    result = await db.execute(select(User))

    return result.scalars().all()