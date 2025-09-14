from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func
from .models import Event, EventType, Invoice

# Weights for each factor (sum to 1.0)
WEIGHTS = {
    "login_frequency": 0.25,
    "feature_adoption": 0.25,
    "support_tickets": 0.15,
    "payment_timeliness": 0.20,
    "api_usage_trend": 0.15,
}

def clamp(x, lo=0.0, hi=100.0):
    return max(lo, min(hi, x))

def score_customer(db: Session, customer_id: int) -> dict:
    now = datetime.utcnow()
    start_90 = now - timedelta(days=90)

    # 1) Login frequency (30 days normalized to a target of 20 logins/month)
    logins_30 = db.query(func.count(Event.id)).filter_by(customer_id=customer_id, type=EventType.login).filter(Event.at >= now - timedelta(days=30)).scalar() or 0
    login_score = clamp((logins_30 / 20) * 100)

    # 2) Feature adoption – count distinct features used in last 90 days out of 10 key features
    # Extract in Python for portability (no DB-specific JSON ops required)
    feat_rows = db.query(Event.meta).filter_by(customer_id=customer_id, type=EventType.feature_use).filter(Event.at >= start_90).all()
    features_used = len({(row[0] or {}).get("feature") for row in feat_rows if (row[0] or {}).get("feature")})
    feature_score = clamp((features_used / 10) * 100)

    # 3) Support tickets – fewer is better. 0=100, 5+=0 in 90-day window
    tickets = db.query(func.count(Event.id)).filter_by(customer_id=customer_id, type=EventType.support_ticket).filter(Event.at >= start_90).scalar() or 0
    if tickets <= 0:
        tickets_score = 100.0
    elif tickets >= 5:
        tickets_score = 0.0
    else:
        tickets_score = clamp(100 - (tickets * 20))

    # 4) Payment timeliness – average days late (0 days = 100, 30+ days = 0) over last 90 days
    inv_q = db.query(Invoice).filter(Invoice.customer_id == customer_id, Invoice.due_at >= start_90)
    delays = []
    for inv in inv_q:
        delay = (inv.paid_at - inv.due_at).days
        delays.append(max(0, delay))
    avg_delay = sum(delays) / len(delays) if delays else 0
    pay_score = clamp(100 - (avg_delay / 30) * 100)

    # 5) API usage trend – combine current level (last 30 days) + simple slope vs last 90 days
    def count_api(days: int):
        return db.query(func.count(Event.id)).filter_by(customer_id=customer_id, type=EventType.api_call).filter(Event.at >= now - timedelta(days=days)).scalar() or 0
    a90 = count_api(90)
    a60 = count_api(60)
    a30 = count_api(30)
    slope = (a30 - (a90 / 3))  # rough month-over-month delta
    api_score = clamp(((a30 / 1000) * 70) + (slope / 200) * 30)

    components = {
        "login_frequency": round(login_score, 2),
        "feature_adoption": round(feature_score, 2),
        "support_tickets": round(tickets_score, 2),
        "payment_timeliness": round(pay_score, 2),
        "api_usage_trend": round(api_score, 2),
    }
    total = sum(components[k] * WEIGHTS[k] for k in WEIGHTS)
    return {"score": round(total, 2), "components": components}
