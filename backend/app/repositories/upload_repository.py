"""Upload persistence helpers."""

from __future__ import annotations

import json

from backend.app.engines.upload_engine.schema import ExtractionResult
from backend.app.models import Upload
from backend.app.repositories.base import BaseRepository


class UploadRepository(BaseRepository):
    def get(self, upload_id: int) -> Upload | None:
        return self.db.get(Upload, upload_id)

    def create(
        self,
        *,
        filename: str,
        content_type: str | None,
        storage_path: str,
        company_id: int | None,
        status: str,
        confidence: float | None,
        parser_name: str | None,
        extraction: ExtractionResult | None,
    ) -> Upload:
        upload = Upload(
            company_id=company_id,
            filename=filename,
            content_type=content_type,
            storage_path=storage_path,
            status=status,
            confidence=confidence,
            parser_name=parser_name,
            extraction_json=json.dumps(extraction.to_dict()) if extraction else None,
            issues_json=json.dumps(
                [
                    {
                        "field": issue.field,
                        "severity": issue.severity,
                        "message": issue.message,
                        "period": issue.period,
                    }
                    for issue in (extraction.issues if extraction else [])
                ]
            )
            if extraction
            else None,
        )
        self.db.add(upload)
        self.db.commit()
        self.db.refresh(upload)
        return upload
