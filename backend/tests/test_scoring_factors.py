from datetime import datetime, timedelta
from app.scoring import score_customer, clamp
from app.models import Customer, Event, EventType, Invoice, Segment

def _dt(days_back=0):
    return datetime.utcnow() - timedelta(days=days_back)

def test_clamp_edges():
    assert clamp(-10) == 0
    assert clamp(0) == 0
    assert clamp(50) == 50
    assert clamp(999) == 100

def test_scoring_branches(db):
    c1 = Customer(name="T Strong", segment=Segment.enterprise)
    db.add(c1); db.commit(); db.refresh(c1)

    for _ in range(40):
        db.add(Event(customer_id=c1.id, type=EventType.login, at=_dt(days_back=5)))

    feats = ["feature_1","feature_2","feature_3","feature_4","feature_5"]
    for f in feats:
        db.add(Event(customer_id=c1.id, type=EventType.feature_use, meta={"feature": f}, at=_dt(10)))

    for d in (90, 60, 30):
        due = _dt(d-2)
        paid = due  # בזמן
        db.add(Invoice(customer_id=c1.id, due_at=due, paid_at=paid, amount=2000.0))

    for _ in range(300):
        db.add(Event(customer_id=c1.id, type=EventType.api_call, at=_dt(10)))
    for _ in range(600):
        db.add(Event(customer_id=c1.id, type=EventType.api_call, at=_dt(80)))

    db.commit()

    s1 = score_customer(db, c1.id)
    assert 0 <= s1["score"] <= 100
    for k,v in s1["components"].items():
        assert 0 <= v <= 100

    c2 = Customer(name="T Tickets", segment=Segment.smb)
    db.add(c2); db.commit(); db.refresh(c2)
    for _ in range(5):
        db.add(Event(customer_id=c2.id, type=EventType.support_ticket, at=_dt(3)))
    db.add(Invoice(customer_id=c2.id, due_at=_dt(20), paid_at=_dt(20), amount=1000.0))
    db.add(Event(customer_id=c2.id, type=EventType.login, at=_dt(1)))
    db.commit()

    s2 = score_customer(db, c2.id)
    assert s2["components"]["support_tickets"] == 0
    assert 0 <= s2["score"] <= 100
