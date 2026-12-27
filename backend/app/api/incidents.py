
from uuid import UUID

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field

from app.models.enums import IncidentSeverity, IncidentStatus
from app.models.incident import Incident
from app.services.incident_repository import incident_repository


router = APIRouter(prefix="/incidents", tags=["Incidents"])


class IncidentCreate(BaseModel):
    service_id: UUID
    title: str = Field(min_length=3, max_length=150)
    description: str = Field(min_length=5)
    severity: IncidentSeverity = IncidentSeverity.MEDIUM
    evidence: list[str] = Field(default_factory=list)


class IncidentStatusUpdate(BaseModel):
    status: IncidentStatus


@router.post(
    "",
    response_model=Incident,
    status_code=status.HTTP_201_CREATED,
)
async def create_incident(payload: IncidentCreate):
    incident = Incident(**payload.model_dump())
    return incident_repository.create(incident)


@router.get("", response_model=list[Incident])
async def get_incidents():
    return incident_repository.get_all()


@router.get("/{incident_id}", response_model=Incident)
async def get_incident(incident_id: UUID):
    incident = incident_repository.get_by_id(incident_id)

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    return incident


@router.patch("/{incident_id}/status", response_model=Incident)
async def update_incident_status(
    incident_id: UUID,
    payload: IncidentStatusUpdate,
):
    incident = incident_repository.get_by_id(incident_id)

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found",
        )

    updated_incident = incident.model_copy(
        update={"status": payload.status}
    )

    return incident_repository.update(updated_incident)
