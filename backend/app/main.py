from fastapi import FastAPI
from backend.app.database.connection import engine, Base
from backend.app.models import database_models
from backend.app.routes.history import router as history_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Energy Intelligence System",
    description="API for household energy forecasting, anomaly detection, and consumption history.",
    version="1.0.0"
)

app.include_router(history_router)


@app.get("/")
def root():
    return {
        "message": "Smart Energy Intelligence System API is running."
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
