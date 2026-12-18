
from datetime import datetime
from pydantic import BaseModel, ConfigDict



class ConsumptionHistoryResponse(BaseModel):
    id: int
    timestamp: datetime
    usage_kw: float
    br_3_ac_kw: float
    br_1_ac_kw: float
    br_2_ac_kw: float
    kitchen_kw: float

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



class SummaryResponse(BaseModel):
    total_readings: int

    average_usage_kw: float
    peak_usage_kw: float
    peak_timestamp: datetime
    minimum_usage_kw: float

    average_br_3_ac_kw: float
    average_br_1_ac_kw: float
    average_br_2_ac_kw: float
    average_kitchen_kw: float

