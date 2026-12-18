from pathlib import Path

import pandas as pd

from ml.forecasting import load_models
from ml.anomaly_detection import load_anomaly_model
from ml.data_loader import FEATURE_COLS


MODEL_DIR = Path("ml/saved_models")


def load_trained_models():
    """
    Load all trained forecasting and anomaly detection models.
    """
    forecasting_models = load_models(MODEL_DIR)
    anomaly_model = load_anomaly_model(
        MODEL_DIR / "isolation_forest.joblib"
    )

    return forecasting_models, anomaly_model

def predict_consumption(forecasting_models, input_data):
    """
    Generate electricity consumption predictions using all forecasting models.
    """

    if not isinstance(input_data, pd.DataFrame):
        raise TypeError("Input data must be a pandas DataFrame.")

    missing_features = [
        feature for feature in FEATURE_COLS
        if feature not in input_data.columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing forecasting features: {missing_features}"
        )

    X = input_data[FEATURE_COLS].copy()

    predictions = {}

    for model_name, model in forecasting_models.items():
        predicted_values = model.predict(X)

        predictions[model_name] = [
            float(value) for value in predicted_values
        ]

    return predictions

def detect_consumption_anomalies(anomaly_model, input_data):
    """
    Detect unusual electricity consumption using Isolation Forest.
    """

    if not isinstance(input_data, pd.DataFrame):
        raise TypeError("Input data must be a pandas DataFrame.")

    required_features = [
        "Usage (kW)",
        "lag_1",
        "lag_24",
        "rolling_mean_3",
        "rolling_mean_24"
    ]

    missing_features = [
        feature for feature in required_features
        if feature not in input_data.columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing anomaly detection features: {missing_features}"
        )

    X = input_data[required_features].copy()

    predictions = anomaly_model.predict(X)

    # Higher values indicate observations that are more anomalous.
    anomaly_scores = anomaly_model.decision_function(X)

    results = []

    for prediction, score in zip(predictions, anomaly_scores):
        results.append({
            "status": "Anomaly" if prediction == -1 else "Normal",
            "anomaly_score": float(score)
        })

    return results