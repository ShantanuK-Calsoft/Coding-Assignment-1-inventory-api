from repositories.inventory_repository import InventoryRepository


class InventoryService:

    def __init__(self):

        self.repository = InventoryRepository()


    def get_inventory_details(
        self,
        db,
        from_date,
        to_date
    ):

        # Validate date range
        if from_date > to_date:
            raise ValueError(
                "fromDate cannot be greater than toDate"
            )

        # Fetch data from repository
        return self.repository.get_inventory_details(
            db,
            from_date,
            to_date
        )