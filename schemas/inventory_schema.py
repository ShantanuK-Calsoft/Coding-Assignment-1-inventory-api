from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class InventoryResponse(BaseModel):

    model_config = ConfigDict(
        populate_by_name=True
    )

    inventory_id: int = Field(
        alias="inventoryId"
    )

    purchase_date: date = Field(
        alias="purchaseDate"
    )

    cost: Decimal

    details: str