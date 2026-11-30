"""Upload endpoints."""

from __future__ import annotations

import json

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from backend.app.api.schemas import UploadResponse, UploadStatusResponse
from backend.app.api.schemas.common import ValidationIssue
from backend.app.db.session import get_db
from backend.app.services.upload_service import UploadService

router = APIRouter(prefix="/uploads", tags=["uploads"])


@router.post("", response_model=UploadResponse)
async def create_upload(
    file: UploadFile = File(...),
    company_id: int | None = Form(default=None),
    company_name: str | None = Form(default=None),
    db: Session = Depends(get_db),
) -> UploadResponse:
    service = UploadService(db)
    try:
        upload, statements, extraction = await service.save_upload(
            file,
            company_id=company_id,
            company_name=company_name,
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

    return UploadResponse(
        upload_id=upload.id,
        filename=upload.filename,
        status=upload.status,
        company_id=upload.company_id,
        confidence=upload.confidence,
        parser_name=upload.parser_name,
        needs_review=extraction.needs_review,
        statement_ids=[item.id for item in statements],
        created_at=upload.created_at,
    )


@router.get("/{upload_id}", response_model=UploadStatusResponse)
def get_upload(upload_id: int, db: Session = Depends(get_db)) -> UploadStatusResponse:
    detail = UploadService(db).get_upload_detail(upload_id)
    if detail is None:
        raise HTTPException(status_code=404, detail="Upload not found")
    upload, statements, extraction = detail
    issues_raw = json.loads(upload.issues_json or "[]")
    return UploadStatusResponse(
        upload_id=upload.id,
        filename=upload.filename,
        status=upload.status,
        company_id=upload.company_id,
        confidence=upload.confidence,
        parser_name=upload.parser_name,
        needs_review=bool(extraction and extraction.get("needs_review")),
        issues=[ValidationIssue.model_validate(item) for item in issues_raw],
        extraction=extraction,
        statement_ids=[item.id for item in statements],
        created_at=upload.created_at,
    )
