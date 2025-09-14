# Deployment Guide & Evidence

## Local Deployment (Docker Compose)
1. Clone the repository
2. Start services:
   ```bash
   docker compose up --build
   ```
3. Seed database:
   ```bash
   docker compose exec api python -c "from app.db import SessionLocal, Base, engine; from app.seed import seed; Base.metadata.create_all(bind=engine); db=SessionLocal(); seed(db); db.close()"
   ```
4. Access services:
   - API: http://localhost:8000
   - Swagger: http://localhost:8000/docs
   - Dashboard: http://localhost:5173

## Evidence (Screenshots)
Please include in a `/screenshots` folder:
- [TODO] Docker Desktop with running containers
- [TODO] Pytest coverage output (≥ 80%)
- [TODO] Dashboard page with customers
- [TODO] Swagger UI showing `/api/customers`
