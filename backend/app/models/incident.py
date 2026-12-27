
from datetime import datetime, timezone
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from app.models.enums import IncidentSeverity, IncidentStatus


class Incident(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    service_id: UUID

    title: str
    description: str

    severity: IncidentSeverity = IncidentSeverity.MEDIUM
    status: IncidentStatus = IncidentStatus.DETECTED

    detected_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    evidence: list[str] = Field(default_factory=list)
    root_cause: str | None = None
