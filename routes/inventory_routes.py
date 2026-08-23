from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.inventory_schema import InventoryResponse
from services.inventory_service import InventoryService


router = APIRouter(
    prefix="/api/inventory",
    tags=["Inventory"]
)


service = InventoryService()


@router.get(
    "/details",
    response_model=list[InventoryResponse]
)
def get_inventory_details(
    fromDate: date,
    toDate: date,
    db: Session = Depends(get_db)
):

    try:

        return service.get_inventory_details(
            db,
            fromDate,
            toDate
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )