# Architecture Overview

## System Diagram (high-level)
```
Frontend (React + Vite)
        │
        ▼
Backend API (FastAPI, Python)
        │
        ▼
PostgreSQL Database
```

## Components

### Frontend (React + Vite)
- Displays customer list and details panel
- Calls REST API endpoints
- Configured via `VITE_API_URL`

### Backend (FastAPI)
- Endpoints for customers, health scores, events, and dashboard redirect
- Business logic in `scoring.py` (5 weighted factors)
- SQLAlchemy ORM models and Pydantic schemas
- CORS enabled for development

### Database (PostgreSQL)
- `customers`: id, name, segment, created_at
- `events`: id, customer_id, type (enum), meta (JSON), at (timestamp)
- `invoices`: id, customer_id, due_at, paid_at, amount

### Deployment (Docker Compose)
- `db`: PostgreSQL with healthcheck
- `api`: FastAPI (depends_on db)
- `web`: React (Vite) dev server

## Configuration & Ports
- **API:** http://localhost:8000  
- **Swagger Docs:** http://localhost:8000/docs  
- **Dashboard:** http://localhost:5173  
- **DB host port:** [TODO: confirm mapped host port, e.g., 5435]

## Data Seeding
- `app/seed.py` creates ~60 customers, 90 days of events, and invoices.

## Testing
- `pytest` + coverage
- Unit tests for scoring logic
- Integration tests for endpoints
- Target coverage ≥ 80%
