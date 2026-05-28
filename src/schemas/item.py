from datetime import datetime
from pydantic import BaseModel, field_validator


class ItemCreate(BaseModel):
    title: str
    description: str | None = None
    price: float
    quantity: int = 0
    owner_id: int

    @field_validator("price")
    @classmethod
    def price_must_be_positive(cls, v: float) -> float:
        if v < 0:
            raise ValueError("Price cannot be negative")
        return v


class ItemUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    price: float | None = None
    quantity: int | None = None


class ItemResponse(BaseModel):
    id: int
    title: str
    description: str | None
    price: float
    quantity: int
    owner_id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
