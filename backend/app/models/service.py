
from uuid import UUID, uuid4

from pydantic import BaseModel, Field

from app.models.enums import ServiceStatus


class Service(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str
    description: str = ""
    environment: str = "development"
    status: ServiceStatus = ServiceStatus.HEALTHY
    endpoint: str | None = None
