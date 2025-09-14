import pytest
from app.db import SessionLocal, Base, engine

@pytest.fixture(scope="function")
def db():
    # (idempotent) 
    Base.metadata.create_all(bind=engine)
    session = SessionLocal()
    try:
        yield session
    finally:
        session.rollback()
        session.close()
