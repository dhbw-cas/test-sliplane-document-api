from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


@dataclass(frozen=True)
class PdfPayload:
    title: str
    created_at: datetime
    name: str | None = None


def generate_pdf(payload: PdfPayload) -> bytes:
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4
    top = height - 72

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(72, top, payload.title)

    pdf.setFont("Helvetica", 11)
    created_at = payload.created_at.astimezone(UTC).strftime("%Y-%m-%d %H:%M:%S UTC")
    pdf.drawString(72, top - 32, f"Created at: {created_at}")

    if payload.name:
        pdf.drawString(72, top - 52, f"Requested by: {payload.name}")

    pdf.showPage()
    pdf.save()

    return buffer.getvalue()
