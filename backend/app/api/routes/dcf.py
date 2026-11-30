"""DCF endpoints."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException

from backend.app.api.schemas import DCFAssumptionsRequest, DCFResultResponse
from backend.app.services.dcf_service import DCFService

router = APIRouter(tags=["dcf"])
service = DCFService()


@router.post("/companies/{company_id}/dcf", response_model=DCFResultResponse)
def run_dcf(company_id: int, assumptions: DCFAssumptionsRequest) -> DCFResultResponse:
    try:
        return service.run(company_id, assumptions)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
