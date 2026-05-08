from __future__ import annotations

import hmac
from hashlib import sha256


def create_download_signature(name: str | None, expires: int, secret: str) -> str:
    payload = _signature_payload(name=name, expires=expires)
    return hmac.new(secret.encode("utf-8"), payload.encode("utf-8"), sha256).hexdigest()


def is_valid_download_signature(
    name: str | None,
    expires: int,
    signature: str,
    secret: str,
    now: int,
) -> bool:
    if expires < now:
        return False

    expected_signature = create_download_signature(name=name, expires=expires, secret=secret)
    return hmac.compare_digest(signature, expected_signature)


def _signature_payload(name: str | None, expires: int) -> str:
    return f"{name or ''}:{expires}"
