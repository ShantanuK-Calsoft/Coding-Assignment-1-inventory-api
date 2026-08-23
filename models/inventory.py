from sqlalchemy import Column, Integer, Date, Numeric

from database import Base


class Inventory(Base):

    __tablename__ = "Inventory"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    purchase_dt = Column(
        Date,
        nullable=False
    )

    cost = Column(
        Numeric(10, 2),
        nullable=False
    )