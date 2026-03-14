import pytest
import os
from app import app
from services.data_service import DataService
from config import Config
import json

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

@pytest.fixture(autouse=True)
def setup_database():
    # Ensure a clean database for each test run
    db_path = Config.DATABASE
    if os.path.exists(db_path):
        os.remove(db_path)
    from database.init_db import init_db
    init_db()


def test_get_sales(client):
    response = client.get("/api/sales")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) > 0
    assert "destination" in data[0]

def test_add_sale(client):
    new_sale = {
        "destination": "Testland",
        "package": "Basic",
        "revenue": 1000.00,
        "booking_date": "2024-01-01"
    }
    response = client.post("/api/sales", json=new_sale)
    assert response.status_code == 201
    assert json.loads(response.data)["status"] == "success"

    # Verify the sale was added
    response = client.get("/api/sales")
    data = json.loads(response.data)
    assert any(s["destination"] == "Testland" for s in data)

def test_get_customers(client):
    response = client.get("/api/customers")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) > 0
    assert "name" in data[0]

def test_get_forecast(client):
    response = client.get("/api/forecast")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) > 0
    assert "predicted_revenue" in data[0]

def test_get_segment(client):
    response = client.get("/api/segment")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) > 0
    assert "segment_name" in data[0]

def test_get_anomaly(client):
    response = client.get("/api/anomaly")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    # Anomalies might not always be present in sample data, so check for list type

def test_dalani_webhook(client):
    booking_data = {
        "booking_id": "DAL-12345",
        "customer_name": "Dalani Test",
        "destination": "Mars",
        "amount": 9999.99,
        "status": "confirmed"
    }
    response = client.post("/api/dalani/webhook", json=booking_data)
    assert response.status_code == 200
    assert json.loads(response.data)["status"] == "success"

    # Verify booking was added
    response = client.get("/api/bookings")
    data = json.loads(response.data)
    assert any(b["dalani_booking_id"] == "DAL-12345" for b in data)

def test_get_reports(client):
    response = client.get("/api/reports")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert "summary" in data
    assert "ai_insights" in data
    assert "total_revenue" in data["summary"]
