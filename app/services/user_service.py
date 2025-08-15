from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.user_repository import UserRepository
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate

class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def create_user(self, db: AsyncSession, user_create: UserCreate):
        hashed = f"hashed_{user_create.password}"
        user = User(
            email=user_create.email,
            full_name=user_create.full_name,
            hashed_password=hashed
        )
        return await self.user_repo.create(db, user)

    async def get_user(self, db: AsyncSession, user_id: int):
        return await self.user_repo.get_by_id(db, user_id)

    async def list_users(self, db: AsyncSession):
        return await self.user_repo.get_all(db)

    async def update_user(self, db: AsyncSession, user_id: int, user_update: UserUpdate):
        values = user_update.dict(exclude_unset=True)
        if "password" in values:
            values["hashed_password"] = f"hashed_{values.pop('password')}"
        return await self.user_repo.update(db, user_id, values)

    async def delete_user(self, db: AsyncSession, user_id: int):
        return await self.user_repo.delete(db, user_id)
