# Secret Santa, Sorted – Backend

## 1. Project Overview

The **Secret Santa, Sorted** backend is a modular FastAPI service designed to power Secret Santa events, participant management, wishlists, and secret gift assignments, with serverless AWS compatibility in mind.

Phase 1 establishes the core backend foundation: application structure, configuration management via Pydantic Settings, health monitoring, OpenAPI documentation, automated testing, and code quality tooling.

---

## 2. Technology Stack

- **Language:** Python 3.14+
- **Web Framework:** FastAPI
- **ASGI Server:** Uvicorn (`uvicorn[standard]`)
- **Serverless Adapter:** Mangum (for future AWS Lambda integration)
- **AWS SDK:** Boto3 (for future AWS integration)
- **Configuration:** Pydantic Settings (`pydantic-settings`)
- **Package & Environment Manager:** `uv`
- **Testing:** `pytest`, `httpx`
- **Linting & Formatting:** `ruff`

---

## 3. Backend Architecture

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI application initialization and router registration
│   ├── config.py        # Pydantic Settings configuration
│   ├── routes/
│   │   ├── __init__.py
│   │   └── health.py    # Health check router (GET /health)
│   ├── models/
│   │   └── __init__.py  # Domain and API schema models (upcoming phases)
│   └── services/
│       └── __init__.py  # Business logic and AWS service wrappers (upcoming phases)
├── tests/
│   └── test_health.py   # Health and documentation endpoint tests
├── .env.example         # Sample environment variables
├── .gitignore
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## 4. Prerequisites

- Windows 11 (PowerShell)
- Python 3.14+
- [uv](https://docs.astral.sh/uv/) installed and available in `PATH`

---

## 5. Installation Instructions (using `uv`)

From the `backend/` directory, synchronize the existing virtual environment and locked dependencies:

```powershell
cd backend
uv sync
```

Optionally, create a local `.env` file from the example template:

```powershell
Copy-Item .env.example .env
```

---

## 6. How to Run the Backend

Start the FastAPI development server with auto-reload from the `backend/` directory:

```powershell
uv run uvicorn app.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

---

## 7. Health Endpoint

- **Endpoint:** `GET /health`
- **URL:** `http://127.0.0.1:8000/health`
- **Expected Response (`200 OK`):**

```json
{
  "status": "healthy",
  "project": "Secret Santa, Sorted",
  "version": "1.0.0"
}
```

---

## 8. Swagger & API Documentation

When the server is running, interactive API documentation and OpenAPI schema endpoints are available at:

- **Swagger UI:** `http://127.0.0.1:8000/docs`
- **ReDoc:** `http://127.0.0.1:8000/redoc`
- **OpenAPI JSON:** `http://127.0.0.1:8000/openapi.json`

---

## 9. How to Execute Tests

Run the test suite with `pytest` from the `backend/` directory:

```powershell
uv run pytest -v
```

---

## 10. How to Run Ruff

Check linting rules:

```powershell
uv run ruff check .
```

Format code:

```powershell
uv run ruff format .
```

Verify formatting without modifying files:

```powershell
uv run ruff format --check .
```
