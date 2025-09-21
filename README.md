# Customer Health Score API & Dashboard

## Overview
A containerized web application that calculates and displays **customer health scores** for a SaaS platform.  

**Stack:**
- **Backend:** FastAPI (Python, SQLAlchemy, Pydantic)
- **Frontend:** React (Vite)
- **Database:** PostgreSQL
- **Deployment:** Docker Compose
- **Testing:** pytest + coverage (≥ 80%)

---

## Run Locally

### Prerequisites
- Docker & Docker Compose installed

### Start the stack
```bash
docker compose up --build
```

### Access the services
- **API:** [http://localhost:8000](http://localhost:8000)  
- **Swagger Docs:** [http://localhost:8000/docs](http://localhost:8000/docs)  
- **Dashboard:** [http://localhost:5173](http://localhost:5173)  

---

## Seed Sample Data
Run once after the stack is running, to generate ~60 customers with 90 days of usage activity:

```bash
docker compose exec api python -c "from app.db import SessionLocal, Base, engine; from app.seed import seed; Base.metadata.create_all(bind=engine); db=SessionLocal(); seed(db); db.close()"
```

---

## Run Tests
Run pytest inside the API container:

```bash
docker compose exec api pytest
```

Target coverage: **≥ 80%**

---

## API Endpoints
- `GET /health` – service health check
- `GET /api/customers` – list all customers with overall health scores
- `GET /api/customers/{id}/health` – detailed score breakdown and recent events
- `POST /api/customers/{id}/events` – record a new event (`login`, `feature_use`, `api_call`, `support_ticket`)
- `GET /api/dashboard` – redirect to frontend

Example:
```bash
curl -X POST http://localhost:8000/api/customers/1/events   -H "Content-Type: application/json"   -d '{"type":"feature_use","meta":{"feature":"feature_9"}}'
```

---

## Health Score Methodology
The score is calculated as a weighted average (0–100) of five factors:

- **Login frequency (25%)** – normalized against a monthly target
- **Feature adoption (25%)** – distinct features used in last 90 days
- **Support tickets (15%)** – penalty for 1–5 tickets (0 best, 5+ worst)
- **Payment timeliness (20%)** – average days late (0 = 100, 30+ = 0)
- **API usage trend (15%)** – current usage + trend between 90→30 days

---

## Notes
- Database host port is mapped to avoid conflict with local Postgres (check `docker-compose.yml` for the chosen host port).  
- In production:  
  - Add Alembic migrations  
  - Harden CORS and secrets handling  
  - Optionally serve built frontend via FastAPI or Nginx  

---

## Deliverables
- **Repository:** [https://github.com/liavbarhum/customer-health-score]  
- **Screenshots:** ./screenshots/
include screenshots of:
![Docker Desktop](./screenshots/docker_desktop.png)
![Coverage](./screenshots/pytest_coverage.png)
![Dashboard](./screenshots/dashboard.png)
![Swagger](./screenshots/swagger_customers.png)
 
