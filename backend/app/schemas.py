from pydantic import BaseModel, ConfigDict
from typing import Optional, Dict, Any, List
from datetime import datetime

class CustomerOut(BaseModel):
    id: int
    name: str
    segment: str
    health_score: float
    model_config = ConfigDict(from_attributes=True)

class HealthBreakdown(BaseModel):
    score: float
    components: Dict[str, float]

class EventIn(BaseModel):
    type: str
    meta: Optional[Dict[str, Any]] = None
    at: Optional[datetime] = None

class EventOut(BaseModel):
    id: int
    type: str
    meta: Dict[str, Any]
    at: datetime
    model_config = ConfigDict(from_attributes=True)

class CustomerDetail(BaseModel):
    id: int
    name: str
    segment: str
    health: HealthBreakdown
    recent_events: List[EventOut]
