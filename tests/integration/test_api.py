import os
from urllib.parse import parse_qs, urlparse

from fastapi.testclient import TestClient

os.environ.setdefault("API_KEY", "test-key")
os.environ.setdefault("LINK_SECRET", "test-link-secret")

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


def test_document_link_returns_signed_download_url() -> None:
    response = client.get("/document-link?name=Max", headers={"X-API-Key": "test-key"})

    assert response.status_code == 200

    parsed_url = urlparse(response.json()["url"])
    query = parse_qs(parsed_url.query)

    assert parsed_url.path == "/document"
    assert query["name"] == ["Max"]
    assert query["expires"]
    assert query["signature"]


def test_document_accepts_signed_download_url() -> None:
    link_response = client.get("/document-link?name=Max", headers={"X-API-Key": "test-key"})
    download_url = link_response.json()["url"]

    response = client.get(download_url)

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/pdf")
    assert response.content.startswith(b"%PDF")


def test_document_rejects_invalid_signature() -> None:
    response = client.get("/document?name=Max&expires=9999999999&signature=invalid")

    assert response.status_code == 401


def test_document_rejects_expired_signature() -> None:
    response = client.get("/document?name=Max&expires=1&signature=invalid")

    assert response.status_code == 401
