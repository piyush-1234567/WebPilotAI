from pydantic import BaseModel, Field
from typing import Optional


class TaskRequest(BaseModel):
    item: str = Field(min_length=2)
    quantity: int = Field(gt=0)
    budget: float = Field(gt=0)
    required_attributes: list[str] = []
    delivery_region: str
    preferred_suppliers: Optional[list[str]] = None