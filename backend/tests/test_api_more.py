# backend/tests/test_api_more.py
from fastapi.testclient import TestClient
from app.main import app
from app.db import SessionLocal, Base, engine
from app.models import Customer, Segment

client = TestClient(app)

def test_dashboard_redirect():
    r = client.get("/api/dashboard")
    assert r.status_code == 200
    assert "Redirecting to dashboard" in r.text or "meta http-equiv='refresh'" in r.text

def test_post_event_success_and_404():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        c = Customer(name="Event OK", segment=Segment.smb)
        db.add(c); db.commit(); db.refresh(c)

        r_ok = client.post(f"/api/customers/{c.id}/events", json={"type":"login"})
        assert r_ok.status_code == 200
        body = r_ok.json()
        assert "id" in body and isinstance(body["id"], int)

        r_missing = client.post("/api/customers/999999/events", json={"type":"login"})
        assert r_missing.status_code == 404

        r_health_missing = client.get("/api/customers/999999/health")
        assert r_health_missing.status_code == 404

    finally:
        db.close()
