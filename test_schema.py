from schemas.inventory_schema import InventoryResponse
from datetime import date
from decimal import Decimal


response = InventoryResponse(
    inventoryId=1,
    purchaseDate=date(2026, 1, 15),
    cost=Decimal("50000.00"),
    details="Laptop Inventory"
)

print(response)
print(response.model_dump())