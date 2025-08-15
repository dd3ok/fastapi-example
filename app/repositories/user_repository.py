from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update as sqlalchemy_update, delete as sqlalchemy_delete
from app.models.user import User

class UserRepository:
    async def get_by_id(self, db: AsyncSession, user_id: int):
        result = await db.execute(select(User).where(User.id == user_id))
        return result.scalars().first()

    async def get_by_email(self, db: AsyncSession, email: str):
        result = await db.execute(select(User).where(User.email == email))
        return result.scalars().first()

    async def get_all(self, db: AsyncSession):
        result = await db.execute(select(User))
        return result.scalars().all()

    async def create(self, db: AsyncSession, user: User):
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user

    async def update(self, db: AsyncSession, user_id: int, values: dict):
        await db.execute(
            sqlalchemy_update(User)
            .where(User.id == user_id)
            .values(**values)
        )
        await db.commit()
        return await self.get_by_id(db, user_id)

    async def delete(self, db: AsyncSession, user_id: int):
        await db.execute(
            sqlalchemy_delete(User)
            .where(User.id == user_id)
        )
        await db.commit()