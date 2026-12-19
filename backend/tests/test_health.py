"""Tests for the health check and API documentation endpoints."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_returns_200() -> None:
    """GET /health should return HTTP 200 OK."""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_status_is_healthy() -> None:
    """GET /health payload should report status as healthy."""
    response = client.get("/health")
    assert response.json()["status"] == "healthy"


def test_health_project_name_is_correct() -> None:
    """GET /health payload should report the expected project name."""
    response = client.get("/health")
    assert response.json()["project"] == "Secret Santa, Sorted"


def test_health_version_is_correct() -> None:
    """GET /health payload should report version 1.0.0."""
    response = client.get("/health")
    assert response.json()["version"] == "1.0.0"


def test_swagger_docs_accessible() -> None:
    """GET /docs should serve Swagger UI successfully."""
    response = client.get("/docs")
    assert response.status_code == 200
    assert "Swagger UI" in response.text


def test_openapi_json_accessible() -> None:
    """GET /openapi.json should return a valid OpenAPI specification."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert schema["info"]["title"] == "Secret Santa, Sorted API"
    assert schema["info"]["version"] == "1.0.0"
    assert "/health" in schema["paths"]


def test_redoc_accessible() -> None:
    """GET /redoc should serve ReDoc documentation successfully."""
    response = client.get("/redoc")
    assert response.status_code == 200
    assert "ReDoc" in response.text
