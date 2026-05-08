# Signavio Document Service

Python service that generates a PDF dynamically and serves it via API.

## Endpoints

- `GET /health` returns `{ "status": "ok" }`
- `GET /document?name=Max` returns a PDF file download

`/document` requires header `X-API-Key` with the configured API key.

## Local development

1. Create `.env` from `.env.example`
2. Install dependencies

```bash
uv sync --dev
```

3. Start server

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8080
```

## Test and quality checks

```bash
uv run ruff check .
uv run ruff format .
uv run mypy .
uv run pytest
```

## Example request

```bash
curl -X GET "http://localhost:8080/document?name=Max" \
  -H "X-API-Key: replace-with-a-strong-secret" \
  --output document.pdf
```

## Docker

Build image:

```bash
docker build -t signavio-document-service .
```

Run container:

```bash
docker run --rm -p 8080:8080 \
  -e API_KEY=replace-with-a-strong-secret \
  -e DOCUMENT_TITLE="Signavio Test Document" \
  signavio-document-service
```
