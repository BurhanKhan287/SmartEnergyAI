import joblib
from pathlib import Path

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor


def initialize_models():
    models = {
        "Linear Regression": LinearRegression(),

        "Random Forest": RandomForestRegressor(
            n_estimators=100,
            max_depth=None,
            min_samples_split=2,
            min_samples_leaf=1,
            random_state=42,
            n_jobs=-1
        )
    }

    return models

def train_models(X_train, y_train):
    models = initialize_models()

    for model_name, model in models.items():
        model.fit(X_train, y_train)

    return models

def generate_predictions(models, X_test):
    predictions = {}

    for model_name, model in models.items():
        predictions[model_name] = model.predict(X_test)

    return predictions


def save_models(models, save_dir="ml/saved_models"):
    save_path = Path(save_dir)
    save_path.mkdir(parents=True, exist_ok=True)

    for model_name, model in models.items():
        filename = model_name.lower().replace(" ", "_") + ".joblib"
        joblib.dump(model, save_path / filename)


def load_models(save_dir="ml/saved_models"):
    save_path = Path(save_dir)

    models = {}

    for filename in ["linear_regression.joblib", "random_forest.joblib"]:
        model_path = save_path / filename

        if not model_path.exists():
            raise FileNotFoundError(f"Model file not found: {model_path}")

        model_name = filename.replace(".joblib", "").replace("_", " ").title()
        models[model_name] = joblib.load(model_path)

    return models
