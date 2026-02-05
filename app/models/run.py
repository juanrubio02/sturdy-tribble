from __future__ import annotations
from datetime import datetime, timezone
from pydantic import BaseModel, Field

def now_utc() -> datetime:
    return datetime.now(timezone.utc)

class RunIn(BaseModel):
    workflow: str = Field(..., min_length=3, max_length=64, examples=["user_onboarding"])
    input: dict = Field(default_factory=dict)

class RunOut(BaseModel):
    run_id: str
    request_id: str
    workflow: str
    status: str
    created_at: datetime
    updated_at: datetime
