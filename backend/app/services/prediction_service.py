import pandas as pd
from pathlib import Path

from ml.inference import (
    load_trained_models,
    predict_consumption,
    detect_consumption_anomalies
)


# Load trained models once when the service is initialized.
forecasting_models, anomaly_model = load_trained_models()


def get_loaded_models():
    """
    Return the already-loaded forecasting and anomaly models.
    """
    return forecasting_models, anomaly_model


from datetime import timedelta

from backend.app.models.database_models import ConsumptionHistory


def prepare_forecast_input(db):
    """
    Prepare the ten features required to predict the next hour.
    """

    records = (
        db.query(ConsumptionHistory)
        .order_by(ConsumptionHistory.timestamp.desc())
        .limit(24)
        .all()
    )

    if len(records) < 24:
        raise ValueError("At least 24 historical readings are required.")

    # Reverse records into chronological order.
    records = records[::-1]

    # Ensure all 24 readings are consecutive hourly observations.
    for i in range(1, len(records)):
        difference = (
            records[i].timestamp - records[i - 1].timestamp
        )

        if difference != timedelta(hours=1):
            raise ValueError(
                "The latest 24 readings are not consecutive hourly records."
            )

    next_timestamp = records[-1].timestamp + timedelta(hours=1)

    usage = [record.usage_kw for record in records]

    input_data = pd.DataFrame([{
        "hour": next_timestamp.hour,
        "day": next_timestamp.day,
        "month": next_timestamp.month,
        "weekday": next_timestamp.weekday(),
        "lag_1": usage[-1],
        "lag_2": usage[-2],
        "lag_3": usage[-3],
        "lag_24": usage[0],
        "rolling_mean_3": sum(usage[-3:]) / 3,
        "rolling_mean_24": sum(usage) / 24
    }])

    return next_timestamp, input_data

def generate_forecasts(db):
    """
    Generate next-hour predictions using both forecasting models.
    """

    timestamp, input_data = prepare_forecast_input(db)

    predictions = predict_consumption(
        forecasting_models,
        input_data
    )

    results = []

    for model_name, values in predictions.items():
        results.append({
            "timestamp": timestamp,
            "predicted_usage_kw": values[0],
            "model_name": model_name
        })

    return results

PROJECT_ROOT = Path(__file__).resolve().parents[3]

PROCESSED_DATA_PATH = (
    PROJECT_ROOT / "data" / "processed" / "hourly_energy_features.csv"
)

def generate_anomalies(db):
    """
    Detect unusual consumption patterns using the trained Isolation Forest model.
    """

    if not PROCESSED_DATA_PATH.exists():
        raise FileNotFoundError(
            f"Processed dataset not found: {PROCESSED_DATA_PATH}"
        )

    df = pd.read_csv(
        PROCESSED_DATA_PATH,
        parse_dates=["datetime"]
    )

    required_columns = [
        "datetime",
        "Usage (kW)",
        "lag_1",
        "lag_24",
        "rolling_mean_3",
        "rolling_mean_24"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    df = df.sort_values("datetime").reset_index(drop=True)

    anomaly_features = df[
        [
            "Usage (kW)",
            "lag_1",
            "lag_24",
            "rolling_mean_3",
            "rolling_mean_24"
        ]
    ]

    detection_results = detect_consumption_anomalies(
        anomaly_model,
        anomaly_features
    )

    anomalies = []

    for (_, row), result in zip(df.iterrows(), detection_results):
        anomalies.append({
            "timestamp": row["datetime"].to_pydatetime(),
            "actual_usage_kw": float(row["Usage (kW)"]),
            "anomaly_score": result["anomaly_score"],
            "status": result["status"]
        })

    return anomalies