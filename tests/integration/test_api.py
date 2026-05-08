import os

from fastapi.testclient import TestClient

os.environ.setdefault("API_KEY", "test-key")

from app.main import app

client = TestClient(app)


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_document_requires_api_key() -> None:
    response = client.get("/document")

    assert response.status_code == 401
    assert response.json() == {"detail": "Unauthorized"}


def test_document_returns_pdf_when_api_key_is_valid() -> None:
    response = client.get("/document?name=Max", headers={"X-API-Key": "test-key"})

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/pdf")
    assert response.headers["content-disposition"] == 'attachment; filename="document.pdf"'
    assert response.content.startswith(b"%PDF")


def test_document_accepts_api_key_query_parameter() -> None:
    response = client.get("/document?name=Max&api_key=test-key")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/pdf")
    assert response.content.startswith(b"%PDF")
