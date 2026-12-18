from datetime import datetime

from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session

from backend.app.database.connection import get_db
from backend.app.models.database_models import ConsumptionHistory


router = APIRouter(
    prefix="/appliances",
    tags=["Appliances"]
)


@router.get("/")
def get_appliance_consumption(
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    limit: int = Query(default=1000, ge=1, le=5000),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):

    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="start_date cannot be later than end_date"
        )

    query = db.query(ConsumptionHistory)

    if start_date:
        query = query.filter(
            ConsumptionHistory.timestamp >= start_date
        )

    if end_date:
        query = query.filter(
            ConsumptionHistory.timestamp <= end_date
        )

    records = (
        query
        .order_by(ConsumptionHistory.timestamp.asc())
        .offset(offset)
        .limit(limit)
        .all()
    )

    return [
        {
            "timestamp": record.timestamp,
            "br_3_ac_kw": record.br_3_ac_kw,
            "br_1_ac_kw": record.br_1_ac_kw,
            "br_2_ac_kw": record.br_2_ac_kw,
            "kitchen_kw": record.kitchen_kw
        }
        for record in records
    ]