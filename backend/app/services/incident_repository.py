
from uuid import UUID

from app.models.incident import Incident


class IncidentRepository:
    def __init__(self):
        self._incidents: dict[UUID, Incident] = {}

    def create(self, incident: Incident) -> Incident:
        self._incidents[incident.id] = incident
        return incident

    def get_by_id(self, incident_id: UUID) -> Incident | None:
        return self._incidents.get(incident_id)

    def get_all(self) -> list[Incident]:
        return list(self._incidents.values())

    def update(self, incident: Incident) -> Incident:
        self._incidents[incident.id] = incident
        return incident

    def delete(self, incident_id: UUID) -> bool:
        return self._incidents.pop(incident_id, None) is not None


incident_repository = IncidentRepository()
