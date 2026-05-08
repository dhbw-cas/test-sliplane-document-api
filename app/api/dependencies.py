import time

from fastapi import Depends, Header, HTTPException, Query, status

from app.core.config import Settings, get_settings
from app.services.link_service import is_valid_download_signature


def require_api_key(
    x_api_key: str | None = Header(default=None, alias="X-API-Key"),
    api_key: str | None = Query(default=None),
    settings: Settings = Depends(get_settings),
) -> None:
    if x_api_key != settings.api_key and api_key != settings.api_key:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")


def require_api_key_or_signature(
    name: str | None = None,
    x_api_key: str | None = Header(default=None, alias="X-API-Key"),
    api_key: str | None = Query(default=None),
    expires: int | None = Query(default=None),
    signature: str | None = Query(default=None),
    settings: Settings = Depends(get_settings),
) -> None:
    if x_api_key == settings.api_key or api_key == settings.api_key:
        return

    if expires is None or signature is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")

    if not is_valid_download_signature(
        name=name,
        expires=expires,
        signature=signature,
        secret=settings.link_secret,
        now=int(time.time()),
    ):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
