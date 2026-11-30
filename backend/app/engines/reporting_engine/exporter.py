"""Report export helpers."""

from __future__ import annotations

from pathlib import Path


class ReportingEngine:
    """Persist generated reports to local storage for MVP."""

    def __init__(self, storage_path: Path) -> None:
        self.storage_path = storage_path
        self.storage_path.mkdir(parents=True, exist_ok=True)

    def write_markdown(self, report_id: int, content: str) -> Path:
        path = self.storage_path / f"report_{report_id}.md"
        path.write_text(content, encoding="utf-8")
        return path
