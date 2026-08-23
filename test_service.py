from database import SessionLocal
from services.inventory_service import InventoryService


service = InventoryService()

db = SessionLocal()

try:

    results = service.get_inventory_details(
        db,
        "2026-01-01",
        "2026-06-30"
    )

    for row in results:
        print(row)

finally:

    db.close()