"""Upload orchestration service for Phase 1 ingestion."""

from __future__ import annotations

import json
import re
import uuid
from pathlib import Path

from fastapi import UploadFile
from sqlalchemy.orm import Session

from backend.app.core.config import get_settings
from backend.app.engines.upload_engine.parser import UploadParser
from backend.app.engines.upload_engine.schema import ExtractionResult
from backend.app.engines.upload_engine.validator import score_period_confidence
from backend.app.models import Statement, Upload
from backend.app.repositories.company_repository import CompanyRepository
from backend.app.repositories.statement_repository import StatementRepository
from backend.app.repositories.upload_repository import UploadRepository


class UploadService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.settings = get_settings()
        self.parser = UploadParser()
        self.companies = CompanyRepository(db)
        self.uploads = UploadRepository(db)
        self.statements = StatementRepository(db)
        self.settings.upload_storage_path.mkdir(parents=True, exist_ok=True)

    async def save_upload(
        self,
        file: UploadFile,
        company_id: int | None = None,
        company_name: str | None = None,
        create_company_if_missing: bool = True,
    ) -> tuple[Upload, list[Statement], ExtractionResult]:
        safe_name = self._safe_filename(file.filename or "upload.bin")
        destination = self.settings.upload_storage_path / f"{uuid.uuid4().hex}_{safe_name}"
        content = await file.read()
        destination.write_bytes(content)

        extraction = self.parser.parse(destination, company_name=company_name)
        if company_id is not None:
            resolved_company_id = self._resolve_company_id(
                company_id=company_id,
                company_name=None,
                create_if_missing=False,
            )
        elif extraction.periods:
            resolved_company_id = self._resolve_company_id(
                company_id=None,
                company_name=company_name or extraction.company_name,
                create_if_missing=create_company_if_missing,
            )
        else:
            resolved_company_id = None

        status = self._status_from_extraction(extraction, resolved_company_id)
        upload = self.uploads.create(
            filename=safe_name,
            content_type=file.content_type,
            storage_path=str(destination),
            company_id=resolved_company_id,
            status=status,
            confidence=extraction.overall_confidence,
            parser_name=extraction.parser_name,
            extraction=extraction,
        )

        created_statements: list[Statement] = []
        if resolved_company_id is not None and extraction.periods:
            for period in extraction.periods:
                period_confidence = score_period_confidence(period)
                statement_status = "needs_review" if extraction.needs_review else "accepted"
                created_statements.append(
                    self.statements.create_from_period(
                        company_id=resolved_company_id,
                        upload_id=upload.id,
                        period=period,
                        status=statement_status,
                        period_confidence=period_confidence,
                    )
                )

        return upload, created_statements, extraction

    def get_upload_detail(self, upload_id: int) -> tuple[Upload, list[Statement], dict | None] | None:
        upload = self.uploads.get(upload_id)
        if upload is None:
            return None
        statements = []
        if upload.company_id is not None:
            statements = [
                item
                for item in self.statements.list_for_company(upload.company_id)
                if item.upload_id == upload.id
            ]
        extraction = json.loads(upload.extraction_json) if upload.extraction_json else None
        return upload, statements, extraction

    def _resolve_company_id(
        self,
        *,
        company_id: int | None,
        company_name: str | None,
        create_if_missing: bool,
    ) -> int | None:
        if company_id is not None:
            company = self.companies.get_company(company_id)
            if company is None:
                raise ValueError(f"Unknown company_id={company_id}")
            return company.id

        if not company_name:
            return None

        existing = self.companies.get_by_name(company_name)
        if existing is not None:
            return existing.id
        if not create_if_missing:
            return None
        return self.companies.create(name=company_name).id

    @staticmethod
    def _status_from_extraction(extraction: ExtractionResult, company_id: int | None) -> str:
        has_errors = any(issue.severity == "error" for issue in extraction.issues)
        if has_errors or not extraction.periods:
            return "failed"
        if company_id is None:
            return "parsed_unassigned"
        if extraction.needs_review:
            return "needs_review"
        return "parsed"

    @staticmethod
    def _safe_filename(filename: str) -> str:
        cleaned = Path(filename).name
        cleaned = re.sub(r"[^\w.\-]+", "_", cleaned)
        return cleaned or "upload.bin"
