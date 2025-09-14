from fastapi.testclient import TestClient
from app.main import app
from app.db import SessionLocal, Base, engine
from app.models import Customer, Segment, Event, EventType
from datetime import datetime, timedelta

client = TestClient(app)

def _dt(days_back=0):
    return datetime.utcnow() - timedelta(days=days_back)

def test_health_endpoint_ok():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_customers_list_and_detail():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        c = Customer(name="API Test Customer", segment=Segment.startup)
        db.add(c); db.commit(); db.refresh(c)
        db.add(Event(customer_id=c.id, type=EventType.login, at=_dt(1)))
        db.commit()

        r = client.get("/api/customers")
        assert r.status_code == 200
        arr = r.json()
        assert isinstance(arr, list)
        assert any(row["id"] == c.id for row in arr)

        r2 = client.get(f"/api/customers/{c.id}/health")
        assert r2.status_code == 200
        body = r2.json()
        assert body["id"] == c.id
        assert "health" in body and "components" in body["health"]
    finally:
        db.close()

def test_post_events_invalid_type():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        c = Customer(name="Bad Event Type", segment=Segment.smb)
        db.add(c); db.commit(); db.refresh(c)
        r = client.post(f"/api/customers/{c.id}/events", json={"type":"not_a_valid_type"})
        assert r.status_code == 400
    finally:
        db.close()
