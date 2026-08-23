from sqlalchemy import Column, Integer, String, ForeignKey

from database import Base


class InventoryDetails(Base):

    __tablename__ = "InventoryDetails"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    inventory_id = Column(
        Integer,
        ForeignKey("Inventory.id"),
        nullable=False
    )

    inventory_details = Column(
        String(255)
    )