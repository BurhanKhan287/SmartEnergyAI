
from sqlalchemy import Column, Integer, Float, DateTime, String
from backend.app.database.connection import Base



class ConsumptionHistory(Base):
    __tablename__ = "consumption_history"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False, unique=True, index=True)
    usage_kw = Column(Float, nullable=False)

    br_3_ac_kw = Column(Float, nullable=False, default=0.0)
    br_1_ac_kw = Column(Float, nullable=False, default=0.0)
    br_2_ac_kw = Column(Float, nullable=False, default=0.0)
    kitchen_kw = Column(Float, nullable=False, default=0.0)



class Forecast(Base):
    __tablename__ = "forecasts"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    predicted_usage_kw = Column(Float, nullable=False)
    model_name = Column(String, nullable=False)


class Anomaly(Base):
    __tablename__ = "anomalies"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    actual_usage_kw = Column(Float, nullable=False)
    anomaly_score = Column(Float, nullable=True)
    status = Column(String, nullable=False)
