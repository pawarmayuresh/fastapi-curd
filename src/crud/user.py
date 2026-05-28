from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import BaseCRUD
from models.user import User
from core.security import hash_password


class UserCRUD(BaseCRUD[User]):

    async def get_by_email(self, db: AsyncSession, email: str) -> User | None:
        result = await db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def create_user(self, db: AsyncSession, name: str, email: str, password: str) -> User:
        return await self.create(db, {
            "name": name,
            "email": email,
            "hashed_password": hash_password(password),
        })


user_crud = UserCRUD(User)
