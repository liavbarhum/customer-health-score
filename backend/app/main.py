import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from .db import Base, engine
from .models import Customer, Event, EventType
from .schemas import CustomerOut, CustomerDetail, EventIn
from .scoring import score_customer
from .deps import get_db

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Customer Health Score API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/api/customers", response_model=list[CustomerOut])
def list_customers(db: Session = Depends(get_db)):
    rows = db.query(Customer).all()
    out = []
    for c in rows:
        s = score_customer(db, c.id)
        out.append({"id": c.id, "name": c.name, "segment": c.segment.value, "health_score": s["score"]})
    return out

@app.get("/api/customers/{cid}/health", response_model=CustomerDetail)
def customer_health(cid: int, db: Session = Depends(get_db)):
    c = db.get(Customer, cid)
    if not c:
        raise HTTPException(404, "Customer not found")
    s = score_customer(db, cid)
    events = db.query(Event).filter(Event.customer_id == cid).order_by(Event.at.desc()).limit(20).all()
    return {
        "id": c.id,
        "name": c.name,
        "segment": c.segment.value,
        "health": s,
        "recent_events": events,
    }

@app.post("/api/customers/{cid}/events")
def record_event(cid: int, ev: EventIn, db: Session = Depends(get_db)):
    if not db.get(Customer, cid):
        raise HTTPException(404, "Customer not found")
    try:
        et = EventType(ev.type)
    except ValueError:
        raise HTTPException(400, "Invalid event type")
    row = Event(customer_id=cid, type=et, meta=ev.meta or {})
    db.add(row)
    db.commit()
    db.refresh(row)
    return {"id": row.id}

@app.get("/api/dashboard", response_class=HTMLResponse)
def dashboard():
    url = os.getenv("FRONTEND_URL", "http://localhost:5173")
    return f"""<html><head><meta http-equiv='refresh' content='0; url={url}'/></head><body>
    <p>Redirecting to dashboard... <a href='{url}'>Open</a></p>
    </body></html>"""
