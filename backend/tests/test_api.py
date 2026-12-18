from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_history_endpoint():
    response = client.get("/history/?limit=1")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_summary_endpoint():
    response = client.get("/summary/")

    assert response.status_code == 200
    assert response.json()["total_readings"] == 8706


def test_appliances_endpoint():
    response = client.get("/appliances/?limit=1")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_forecast_endpoint():
    response = client.get("/forecast/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_anomaly_endpoint():
    response = client.get("/anomalies/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_invalid_history_date_range():
    response = client.get(
        "/history/",
        params={
            "start_date": "2024-06-01T00:00:00",
            "end_date": "2024-01-01T00:00:00"
        }
    )

    assert response.status_code == 400


def test_invalid_forecast_date_range():
    response = client.get(
        "/forecast/",
        params={
            "start_date": "2024-06-01T00:00:00",
            "end_date": "2024-01-01T00:00:00"
        }
    )

    assert response.status_code == 400


def test_invalid_anomaly_date_range():
    response = client.get(
        "/anomalies/",
        params={
            "start_date": "2024-06-01T00:00:00",
            "end_date": "2024-01-01T00:00:00"
        }
    )

    assert response.status_code == 400