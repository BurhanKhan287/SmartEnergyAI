from datetime import datetime

from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session

from backend.app.database.connection import get_db
from backend.app.models.database_models import Anomaly
from backend.app.schemas.schemas import AnomalyResponse
from backend.app.services.prediction_service import generate_anomalies


router = APIRouter(
    prefix="/anomalies",
    tags=["Anomalies"]
)


@router.get("/", response_model=list[AnomalyResponse])
def get_anomalies(
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    status: str | None = None,
    limit: int = Query(default=1000, ge=1, le=5000),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):

    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="start_date cannot be later than end_date"
        )

    query = db.query(Anomaly)

    if start_date:
        query = query.filter(
            Anomaly.timestamp >= start_date
        )

    if end_date:
        query = query.filter(
            Anomaly.timestamp <= end_date
        )

    if status:
        query = query.filter(
            Anomaly.status == status
        )

    anomalies = (
        query
        .order_by(Anomaly.timestamp.asc())
        .offset(offset)
        .limit(limit)
        .all()
    )

    return anomalies


@router.post("/detect")
def detect_anomalies(db: Session = Depends(get_db)):
    try:
        results = generate_anomalies(db)

        db.query(Anomaly).delete(synchronize_session=False)

        saved_anomalies = [
            Anomaly(**result) for result in results
        ]

        db.add_all(saved_anomalies)
        db.commit()

        anomaly_count = sum(
            1 for result in results
            if result["status"] == "Anomaly"
        )

        normal_count = len(results) - anomaly_count

        return {
            "message": "Anomaly detection completed successfully.",
            "total_readings": len(results),
            "anomalies_detected": anomaly_count,
            "normal_readings": normal_count
        }

    except Exception:
        db.rollback()
        raise