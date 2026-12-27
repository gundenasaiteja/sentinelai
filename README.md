# SentinelAI — Production Incident Investigation & Safe Remediation Platform

SentinelAI is an incident management platform under development, designed to help engineering teams investigate production incidents, understand service health, and move towards safe, controlled remediation.

The project aims to bring service monitoring, incident investigation, AI-assisted reasoning, and recovery verification into a unified workflow.

> **Project status:** In active development. The current implementation focuses on the FastAPI backend foundation, incident management APIs, data models, and automated tests.

## 1. Problem Statement

Production incidents can be difficult to diagnose because relevant information is scattered across logs, metrics, services, and monitoring tools.

SentinelAI aims to simplify this process by building a platform that can:

- Maintain information about monitored services.
- Track and manage production incidents.
- Collect and analyze service telemetry.
- Identify unusual system behavior.
- Assist engineers with incident investigation.
- Support controlled remediation and recovery verification.

## 2. Current Implementation

The initial backend foundation includes:

- **FastAPI application:** Backend application with API endpoints.
- **Incident management:** API routes for creating, retrieving, and updating incidents.
- **Structured data models:** Models for services, metrics, incidents, and incident-related enums.
- **Incident repository:** A dedicated service layer for incident data operations.
- **Configuration management:** Centralized application configuration.
- **Automated testing:** API and data-model tests using pytest.

### Test Results

The current backend test suite contains 9 tests.

- 9 tests passed.
- 0 test failures.

Run the tests locally using:

```bash
python -m pytest backend/tests -v
```

## 3. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| API validation | Pydantic |
| Testing | Pytest |
| API testing | FastAPI TestClient |
| Version control | Git, GitHub |

## 4. Project Structure

```text
SentinelAI/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   ├── api/
│   │   │   └── incidents.py
│   │   ├── core/
│   │   │   └── config.py
│   │   ├── models/
│   │   │   ├── enums.py
│   │   │   ├── incident.py
│   │   │   ├── metric.py
│   │   │   └── service.py
│   │   ├── services/
│   │   │   └── incident_repository.py
│   │   └── main.py
│   │
│   └── tests/
│       ├── test_main.py
│       └── test_models.py
│
├── .env.example
├── .gitignore
└── requirements.txt
```

## 5. Getting Started

### Prerequisites

- Python 3.10+
- pip
- Git

### Clone the repository

```bash
git clone https://github.com/gundenasaiteja/sentinelai.git
cd sentinelai
```

### Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start the backend

From the project root:

```bash
cd backend
uvicorn app.main:app --reload
```

The API server should be available at:

```text
http://127.0.0.1:8000
```

Explore the interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

## 6. Running Tests

From the project root:

```bash
python -m pytest backend/tests -v
```

## 7. Development Roadmap

The following capabilities are planned for future development:

- [ ] Service registry and service lifecycle management
- [ ] Telemetry collection and ingestion
- [ ] Metrics monitoring and anomaly detection
- [ ] Incident correlation and investigation workflows
- [ ] AI-assisted incident analysis
- [ ] Root cause analysis and evidence aggregation
- [ ] Safe remediation with approval mechanisms
- [ ] Recovery verification and incident reporting
- [ ] Frontend dashboard for incident visibility

## 8. Design Goals

SentinelAI is being developed around four principles:

1. **Observability:** Make relevant service and incident information accessible.
2. **Explainability:** Provide evidence-backed investigation results.
3. **Safety:** Keep remediation controlled, auditable, and subject to appropriate safeguards.
4. **Reliability:** Verify recovery rather than assuming an action resolved an incident.

## 9. Repository

GitHub: https://github.com/gundenasaiteja/sentinelai

---

*SentinelAI is an actively developed engineering project exploring production incident management, observability, and AI-assisted operations.*