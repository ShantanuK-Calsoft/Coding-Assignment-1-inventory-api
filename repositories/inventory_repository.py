from sqlalchemy import text
from sqlalchemy.orm import Session


class InventoryRepository:

    def get_inventory_details(
        self,
        db: Session,
        from_date,
        to_date
    ):

        query = text("""
            SELECT
                i.id AS inventory_id,
                i.purchase_dt AS purchase_date,
                i.cost AS cost,
                d.inventory_details AS details
            FROM Inventory i
            INNER JOIN InventoryDetails d
                ON i.id = d.inventory_id
            WHERE i.purchase_dt BETWEEN :from_date AND :to_date
            ORDER BY i.purchase_dt
        """)

        result = db.execute(
            query,
            {
                "from_date": from_date,
                "to_date": to_date
            }
        )

        return result.mappings().all()