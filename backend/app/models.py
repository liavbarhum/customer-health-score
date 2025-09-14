from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey, JSON, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from .db import Base
import enum

class Segment(str, enum.Enum):
    enterprise = "enterprise"
    smb = "smb"
    startup = "startup"

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    segment = Column(Enum(Segment), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    events = relationship("Event", back_populates="customer", cascade="all, delete-orphan")
    invoices = relationship("Invoice", back_populates="customer", cascade="all, delete-orphan")

class EventType(str, enum.Enum):
    login = "login"
    feature_use = "feature_use"
    api_call = "api_call"
    support_ticket = "support_ticket"

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), index=True)
    type = Column(Enum(EventType), index=True, nullable=False)
    meta = Column(JSON, default={})
    at = Column(DateTime, default=datetime.utcnow, index=True)
    customer = relationship("Customer", back_populates="events")

class Invoice(Base):
    __tablename__ = "invoices"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), index=True)
    due_at = Column(DateTime, nullable=False)
    paid_at = Column(DateTime, nullable=False)
    amount = Column(Float, default=0.0)
    customer = relationship("Customer", back_populates="invoices")
