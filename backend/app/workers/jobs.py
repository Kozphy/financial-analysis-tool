"""Placeholder background job definitions."""

from __future__ import annotations


def enqueue_parse_job(upload_id: int) -> str:
    """Return a fake job id until a real queue is introduced."""
    return f"parse-{upload_id}"


def enqueue_report_job(report_id: int) -> str:
    """Return a fake job id until a real queue is introduced."""
    return f"report-{report_id}"
