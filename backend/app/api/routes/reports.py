"""Report endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.schemas import ReportCreateRequest, ReportResponse
from backend.app.db.session import get_db
from backend.app.services.report_service import ReportService

router = APIRouter(prefix="/reports", tags=["reports"])


@router.post("", response_model=ReportResponse)
def create_report(payload: ReportCreateRequest, db: Session = Depends(get_db)) -> ReportResponse:
    try:
        report = ReportService(db).create_draft(
            company_id=payload.company_id,
            ratios={},
            risks=["Connect analysis outputs before production use."],
            valuation_summary="DCF summary placeholder for skeleton wiring.",
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return ReportResponse.model_validate(report)
