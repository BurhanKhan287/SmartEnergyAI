import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def evaluate_regression(y_true, y_pred):
    if len(y_true) == 0:
        raise ValueError("Actual values cannot be empty.")

    if len(y_true) != len(y_pred):
        raise ValueError("Actual and predicted values must have equal lengths.")

    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred) if len(y_true) >= 2 else None

    return {
        "MAE": float(mae),
        "RMSE": float(rmse),
        "R2": float(r2) if r2 is not None else None
    }


def compare_models(y_true, predictions):
    if not predictions:
        raise ValueError("At least one model prediction is required.")

    results = {}

    for model_name, y_pred in predictions.items():
        results[model_name] = evaluate_regression(y_true, y_pred)

    return results
