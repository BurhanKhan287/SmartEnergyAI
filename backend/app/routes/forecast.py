
from datetime import datetime

from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session

from backend.app.database.connection import get_db
from backend.app.models.database_models import Forecast
from backend.app.schemas.schemas import ForecastResponse
from backend.app.services.prediction_service import generate_forecasts


router = APIRouter(
    prefix="/forecast",
    tags=["Forecast"]
)


@router.get("/", response_model=list[ForecastResponse])
def get_forecasts(
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    model_name: str | None = None,
    limit: int = Query(default=1000, ge=1, le=5000),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    if start_date and end_date and start_date > end_date:
      raise HTTPException(
        status_code=400,
        detail="start_date cannot be later than end_date"
    )
    query = db.query(Forecast)

    if start_date:
        query = query.filter(
            Forecast.timestamp >= start_date
        )

    if end_date:
        query = query.filter(
            Forecast.timestamp <= end_date
        )

    if model_name:
        query = query.filter(
            Forecast.model_name == model_name
        )

    forecasts = (
        query
        .order_by(Forecast.timestamp.asc())
        .offset(offset)
        .limit(limit)
        .all()
    )

    return forecasts

@router.post("/generate", response_model=list[ForecastResponse])
def create_forecasts(db: Session = Depends(get_db)):

    try:
        predictions = generate_forecasts(db)

        saved_forecasts = []

        for prediction in predictions:
            forecast = Forecast(**prediction)
            db.add(forecast)
            saved_forecasts.append(forecast)

        db.commit()

        for forecast in saved_forecasts:
            db.refresh(forecast)

        return saved_forecasts

    except ValueError as error:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        db.rollback()
        raise
