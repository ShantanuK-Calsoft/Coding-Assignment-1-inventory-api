from database import SessionLocal
from repositories.inventory_repository import InventoryRepository


repository = InventoryRepository()

db = SessionLocal()

try:

    results = repository.get_inventory_details(
        db,
        "2026-01-01",
        "2026-06-30"
    )

    for row in results:
        print(row)

finally:

    db.close()