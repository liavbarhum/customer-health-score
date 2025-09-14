import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from .models import Customer, Event, EventType, Invoice, Segment

SEGMENTS = [Segment.enterprise, Segment.smb, Segment.startup]
FEATURES = [f"feature_{i}" for i in range(1, 16)]

def seed(db: Session, n_customers: int = 60):
    random.seed(42)
    now = datetime.utcnow()

    customers = []
    for i in range(n_customers):
        c = Customer(name=f"Customer {i+1}", segment=random.choice(SEGMENTS))
        customers.append(c)
        db.add(c)
    db.commit()

    # Events over the last 90 days
    for c in customers:
        # logins
        base = random.randint(5, 60)
        for _ in range(base):
            at = now - timedelta(days=random.randint(0, 89), hours=random.randint(0, 23))
            db.add(Event(customer_id=c.id, type=EventType.login, at=at))

        # feature usage
        used = random.sample(FEATURES, k=random.randint(2, 12))
        for f in used:
            for _ in range(random.randint(1, 6)):
                at = now - timedelta(days=random.randint(0, 89), hours=random.randint(0, 23))
                db.add(Event(customer_id=c.id, type=EventType.feature_use, at=at, meta={"feature": f}))

        # API calls
        for _ in range(random.randint(50, 250)):
            at = now - timedelta(days=random.randint(0, 89), hours=random.randint(0, 23))
            db.add(Event(customer_id=c.id, type=EventType.api_call, at=at))

        # support tickets
        for _ in range(random.randint(0, 6)):
            at = now - timedelta(days=random.randint(0, 89), hours=random.randint(0, 23))
            db.add(Event(customer_id=c.id, type=EventType.support_ticket, at=at))

        # invoices (one per month for last 3 months)
        for m in [90, 60, 30]:
            due = now - timedelta(days=m-2)
            delay = max(0, random.randint(-2, 20))
            paid = due + timedelta(days=delay)
            db.add(Invoice(customer_id=c.id, due_at=due, paid_at=paid, amount=random.randint(1000, 5000)))
    db.commit()
