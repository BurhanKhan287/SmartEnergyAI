
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from backend.app.database.connection import get_db
from backend.app.models.database_models import ConsumptionHistory
from backend.app.schemas.schemas import ConsumptionHistoryResponse

router = APIRouter(
    prefix="/history",
    tags=["History"]
)


@router.get("/", response_model=list[ConsumptionHistoryResponse])
def get_consumption_history(db: Session = Depends(get_db)):
    records = (
        db.query(ConsumptionHistory)
        .order_by(ConsumptionHistory.timestamp.asc())
        .all()
    )

    return records
