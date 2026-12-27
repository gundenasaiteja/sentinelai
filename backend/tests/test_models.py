
from uuid import UUID

import pytest
from pydantic import ValidationError

from app.models.enums import (
    IncidentSeverity,
    IncidentStatus,
    ServiceStatus,
)
from app.models.service import Service
from app.models.metric import Metric
from app.models.incident import Incident


# Reusable helper to create a valid service
def create_test_service():
    return Service(
        name="Payment Service",
        description="Test payment processing service",
    )


def test_service_creation():
    service = create_test_service()

    assert service.name == "Payment Service"
    assert service.status == ServiceStatus.HEALTHY
    assert isinstance(service.id, UUID)


def test_metric_creation():
    service = create_test_service()

    metric = Metric(
        service_id=service.id,
        name="cpu_usage",
        value=85.5,
        unit="percent",
    )

    assert metric.name == "cpu_usage"
    assert metric.value == 85.5
    assert metric.timestamp is not None


def test_incident_creation():
    service = create_test_service()

    incident = Incident(
        service_id=service.id,
        title="High CPU Usage",
        description="CPU usage exceeded the threshold",
        severity=IncidentSeverity.HIGH,
    )

    assert incident.title == "High CPU Usage"
    assert incident.severity == IncidentSeverity.HIGH
    assert incident.status == IncidentStatus.DETECTED
    assert isinstance(incident.id, UUID)


def test_incident_default_values():
    service = create_test_service()

    incident = Incident(
        service_id=service.id,
        title="High Latency",
        description="Response latency increased",
    )

    assert incident.severity == IncidentSeverity.MEDIUM
    assert incident.status == IncidentStatus.DETECTED
    assert incident.evidence == []
    assert incident.root_cause is None


def test_evidence_lists_are_independent():
    service = create_test_service()

    incident_one = Incident(
        service_id=service.id,
        title="Incident One",
        description="First incident",
    )

    incident_two = Incident(
        service_id=service.id,
        title="Incident Two",
        description="Second incident",
    )

    incident_one.evidence.append("CPU usage reached 95%")

    assert len(incident_one.evidence) == 1
    assert len(incident_two.evidence) == 0


def test_invalid_metric_value():
    service = create_test_service()

    with pytest.raises(ValidationError):
        Metric(
            service_id=service.id,
            name="cpu_usage",
            value="not-a-number",
            unit="percent",
        )
