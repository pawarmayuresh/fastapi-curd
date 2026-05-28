from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from crud.base import BaseCRUD
from models.item import Item


class ItemCRUD(BaseCRUD[Item]):

    async def get_by_owner(self, db: AsyncSession, owner_id: int) -> list[Item]:
        result = await db.execute(select(Item).where(Item.owner_id == owner_id))
        return list(result.scalars().all())


item_crud = ItemCRUD(Item)
