import time
from datetime import UTC, datetime

from fastapi import APIRouter, Depends, Request
from fastapi.responses import Response

from app.api.dependencies import require_api_key, require_api_key_or_signature
from app.core.config import Settings, get_settings
from app.services.link_service import create_download_signature
from app.services.pdf_service import PdfPayload, generate_pdf

router = APIRouter()


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/document-link", dependencies=[Depends(require_api_key)])
def get_document_link(
    request: Request,
    name: str | None = None,
    settings: Settings = Depends(get_settings),
) -> dict[str, str]:
    expires = int(time.time()) + settings.download_link_ttl_seconds
    signature = create_download_signature(name=name, expires=expires, secret=settings.link_secret)
    url = request.url_for("get_document").include_query_params(
        name=name,
        expires=expires,
        signature=signature,
    )
    return {"url": str(url)}


@router.get("/document", dependencies=[Depends(require_api_key_or_signature)])
def get_document(name: str | None = None, settings: Settings = Depends(get_settings)) -> Response:
    payload = PdfPayload(
        title=settings.document_title,
        created_at=datetime.now(tz=UTC),
        name=name,
    )
    pdf_bytes = generate_pdf(payload)

    headers = {"Content-Disposition": 'attachment; filename="document.pdf"'}
    return Response(content=pdf_bytes, media_type="application/pdf", headers=headers)
