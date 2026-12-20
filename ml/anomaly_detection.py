import joblib
from pathlib import Path
from sklearn.ensemble import IsolationForest

ANOMALY_FEATURES = [
    "Usage (kW)",
    "lag_1",
    "lag_24",
    "rolling_mean_3",
    "rolling_mean_24"
]


def initialize_anomaly_model():
    model = IsolationForest(
        n_estimators=100,
        contamination=0.05,
        random_state=42,
        n_jobs=-1
    )

    return model

def select_anomaly_features(df):
    missing_features = [
        feature for feature in ANOMALY_FEATURES
        if feature not in df.columns
    ]

    if missing_features:
        raise ValueError(
            f"Missing anomaly features: {missing_features}"
        )

    return df[ANOMALY_FEATURES]

def detect_anomalies(model, X, y):
    X = X.copy()
    X["Usage (kW)"] = y

    X = select_anomaly_features(X)

    predictions = model.predict(X)

    return predictions

def train_anomaly_model(X_train, y_train):
    X_train = X_train.copy()
    X_train["Usage (kW)"] = y_train

    X_train = select_anomaly_features(X_train)

    model = initialize_anomaly_model()
    model.fit(X_train)

    return model

def format_anomaly_labels(predictions):
    labels = []

    for prediction in predictions:
        if prediction == -1:
            labels.append("Anomaly")
        else:
            labels.append("Normal")

    return labels

def save_anomaly_model(model, save_path="ml/saved_models/isolation_forest.joblib"):
    path = Path(save_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(model, path)

def load_anomaly_model(load_path="ml/saved_models/isolation_forest.joblib"):
    path = Path(load_path)

    if not path.exists():
        raise FileNotFoundError(f"Anomaly model not found: {path}")

    return joblib.load(path)