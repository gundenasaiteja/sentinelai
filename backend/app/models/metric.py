
from datetime import datetime, timezone
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class Metric(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    service_id: UUID
    name: str
    value: float
    unit: str
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
