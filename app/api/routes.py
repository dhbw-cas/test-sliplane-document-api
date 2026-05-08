from datetime import UTC, datetime

from fastapi import APIRouter, Depends
from fastapi.responses import Response

from app.api.dependencies import require_api_key
from app.core.config import Settings, get_settings
from app.services.pdf_service import PdfPayload, generate_pdf

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/document", dependencies=[Depends(require_api_key)])
def get_document(name: str | None = None, settings: Settings = Depends(get_settings)) -> Response:
    payload = PdfPayload(
        title=settings.document_title,
        created_at=datetime.now(tz=UTC),
        name=name,
    )
    pdf_bytes = generate_pdf(payload)

    headers = {"Content-Disposition": 'attachment; filename="document.pdf"'}
    return Response(content=pdf_bytes, media_type="application/pdf", headers=headers)
