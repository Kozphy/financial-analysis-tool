"""Statement endpoints."""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.api.schemas.common import ValidationIssue
from backend.app.api.schemas.statements import (
    StatementListResponse,
    StatementPatchRequest,
    StatementResponse,
)
from backend.app.db.session import get_db
from backend.app.services.statement_service import StatementService

router = APIRouter(tags=["statements"])


def _to_response(payload: dict) -> StatementResponse:
    return StatementResponse(
        id=payload["id"],
        company_id=payload["company_id"],
        upload_id=payload["upload_id"],
        period=payload["period"],
        statement_type=payload["statement_type"],
        status=payload["status"],
        confidence=payload["confidence"],
        fields=payload["fields"],
        field_confidence=payload["field_confidence"],
        issues=[ValidationIssue.model_validate(item) for item in payload["issues"]],
        created_at=payload["created_at"],
        updated_at=payload.get("updated_at"),
    )


@router.get("/companies/{company_id}/statements", response_model=StatementListResponse)
def list_statements(company_id: int, db: Session = Depends(get_db)) -> StatementListResponse:
    service = StatementService(db)
    try:
        statements = service.list_statements(company_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    serialized = [service.serialize(item) for item in statements]
    needs_review = sum(1 for item in statements if item.status == "needs_review")
    return StatementListResponse(
        company_id=company_id,
        statements=[_to_response(item) for item in serialized],
        meta={"count": len(serialized), "needs_review": needs_review},
    )


@router.get(
    "/companies/{company_id}/statements/{statement_id}",
    response_model=StatementResponse,
)
def get_statement(
    company_id: int,
    statement_id: int,
    db: Session = Depends(get_db),
) -> StatementResponse:
    service = StatementService(db)
    try:
        statement = service.get_statement(company_id, statement_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return _to_response(service.serialize(statement))


@router.patch(
    "/companies/{company_id}/statements/{statement_id}",
    response_model=StatementResponse,
)
def patch_statement(
    company_id: int,
    statement_id: int,
    payload: StatementPatchRequest,
    db: Session = Depends(get_db),
) -> StatementResponse:
    service = StatementService(db)
    try:
        statement = service.patch_statement(
            company_id,
            statement_id,
            fields=payload.fields,
            status=payload.status,
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return _to_response(service.serialize(statement))
