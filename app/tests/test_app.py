
import pytest
from unittest.mock import patch

from src.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_home_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200

    data = response.get_json()
    assert data["status"] == "running"


def test_health_endpoint(client):
    with patch("src.app.db.session.execute") as mock_execute:
        mock_execute.return_value = None

        response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["database"] == "connected"


def test_add_vehicle_missing_fields(client):
    response = client.post("/api/vehicles", json={})

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_create_booking_invalid_data(client):
    response = client.post("/api/bookings", json={})

    assert response.status_code == 400
    assert "error" in response.get_json()
