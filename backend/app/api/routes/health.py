"""Health endpoint."""

from __future__ import annotations

from fastapi import APIRouter

from backend.app import __version__
from backend.app.api.schemas import HealthResponse
from backend.app.core.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    settings = get_settings()
    return HealthResponse(service=settings.app_name, status="ok", version=__version__)
