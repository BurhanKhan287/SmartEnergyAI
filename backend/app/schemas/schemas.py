
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class ConsumptionHistoryResponse(BaseModel):
    id: int
    timestamp: datetime
    usage_kw: float

    model_config = ConfigDict(from_attributes=True)


class ForecastResponse(BaseModel):
    id: int
    timestamp: datetime
    predicted_usage_kw: float
    model_name: str

    model_config = ConfigDict(from_attributes=True)


class AnomalyResponse(BaseModel):
    id: int
    timestamp: datetime
    actual_usage_kw: float
    anomaly_score: float | None
    status: str

    model_config = ConfigDict(from_attributes=True)
