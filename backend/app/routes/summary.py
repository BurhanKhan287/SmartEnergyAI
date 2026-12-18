
from datetime import datetime

from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from backend.app.database.connection import get_db
from backend.app.models.database_models import ConsumptionHistory
from backend.app.schemas.schemas import SummaryResponse


router = APIRouter(
    prefix="/summary",
    tags=["Summary"]
)


@router.get("/", response_model=SummaryResponse)
def get_consumption_summary(
    start_date: datetime | None = None,
    end_date: datetime | None = None,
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

    total_readings = query.count()

    if total_readings == 0:
        raise HTTPException(
            status_code=404,
            detail="No consumption records found for the selected period."
        )

    stats = query.with_entities(
        func.avg(ConsumptionHistory.usage_kw),
        func.max(ConsumptionHistory.usage_kw),
        func.min(ConsumptionHistory.usage_kw),
        func.avg(ConsumptionHistory.br_3_ac_kw),
        func.avg(ConsumptionHistory.br_1_ac_kw),
        func.avg(ConsumptionHistory.br_2_ac_kw),
        func.avg(ConsumptionHistory.kitchen_kw)
    ).one()

    peak_record = (
        query
        .order_by(ConsumptionHistory.usage_kw.desc(),
                  ConsumptionHistory.timestamp.asc())
        .first()
    )

    return {
        "total_readings": total_readings,
        "average_usage_kw": stats[0],
        "peak_usage_kw": stats[1],
        "peak_timestamp": peak_record.timestamp,
        "minimum_usage_kw": stats[2],
        "average_br_3_ac_kw": stats[3],
        "average_br_1_ac_kw": stats[4],
        "average_br_2_ac_kw": stats[5],
        "average_kitchen_kw": stats[6]
    }
