from sqlalchemy import select
from database import AsyncSessionLocal
from models import User

# CREATE
async def create_user(name: str, email: str):
    async with AsyncSessionLocal() as session:
        user = User(name=name, email=email)

        session.add(user)
        await session.commit()
        await session.refresh(user)

        return user


# READ
async def get_users():
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            select(User)
        )

        return result.scalars().all()


# UPDATE
async def update_user(user_id: int, new_name: str):
    async with AsyncSessionLocal() as session:
        user = await session.get(User, user_id)

        if user:
            user.name = new_name
            await session.commit()
            await session.refresh(user)

        return user


# DELETE
async def delete_user(user_id: int):
    async with AsyncSessionLocal() as session:
        user = await session.get(User, user_id)

        if user:
            await session.delete(user)
            await session.commit()

        return user