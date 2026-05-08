from datetime import UTC, datetime

from app.services.pdf_service import PdfPayload, generate_pdf


def test_generate_pdf_returns_non_empty_pdf_bytes() -> None:
    payload = PdfPayload(
        title="Test",
        created_at=datetime(2026, 1, 1, 12, 0, 0, tzinfo=UTC),
        name="Max",
    )

    pdf_bytes = generate_pdf(payload)

    assert pdf_bytes.startswith(b"%PDF")
    assert len(pdf_bytes) > 500
