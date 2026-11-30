"""Thin HTTP client for backend APIs."""

from __future__ import annotations

from typing import Any

import httpx

DEFAULT_BASE_URL = "http://127.0.0.1:8000/api/v1"


class APIClient:
    def __init__(self, base_url: str = DEFAULT_BASE_URL) -> None:
        self.base_url = base_url.rstrip("/")

    def health(self) -> dict[str, Any]:
        with httpx.Client(timeout=10.0) as client:
            response = client.get(f"{self.base_url}/health")
            response.raise_for_status()
            return response.json()

    def list_companies(self) -> list[dict[str, Any]]:
        with httpx.Client(timeout=10.0) as client:
            response = client.get(f"{self.base_url}/companies")
            response.raise_for_status()
            return response.json()

    def create_company(self, name: str, ticker: str | None = None) -> dict[str, Any]:
        payload = {"name": name, "ticker": ticker}
        with httpx.Client(timeout=10.0) as client:
            response = client.post(f"{self.base_url}/companies", json=payload)
            response.raise_for_status()
            return response.json()

    def upload_statement(
        self,
        filename: str,
        content: bytes,
        content_type: str | None = None,
        company_id: int | None = None,
        company_name: str | None = None,
    ) -> dict[str, Any]:
        data: dict[str, Any] = {}
        if company_id is not None:
            data["company_id"] = str(company_id)
        if company_name:
            data["company_name"] = company_name
        files = {
            "file": (filename, content, content_type or "application/octet-stream"),
        }
        with httpx.Client(timeout=60.0) as client:
            response = client.post(f"{self.base_url}/uploads", data=data, files=files)
            response.raise_for_status()
            return response.json()

    def get_upload(self, upload_id: int) -> dict[str, Any]:
        with httpx.Client(timeout=20.0) as client:
            response = client.get(f"{self.base_url}/uploads/{upload_id}")
            response.raise_for_status()
            return response.json()

    def list_statements(self, company_id: int) -> dict[str, Any]:
        with httpx.Client(timeout=20.0) as client:
            response = client.get(f"{self.base_url}/companies/{company_id}/statements")
            response.raise_for_status()
            return response.json()

    def patch_statement(
        self,
        company_id: int,
        statement_id: int,
        fields: dict[str, float],
        status: str = "accepted",
    ) -> dict[str, Any]:
        payload = {"fields": fields, "status": status}
        with httpx.Client(timeout=20.0) as client:
            response = client.patch(
                f"{self.base_url}/companies/{company_id}/statements/{statement_id}",
                json=payload,
            )
            response.raise_for_status()
            return response.json()

    def compute_ratios(self, company_id: int, fields: dict[str, float]) -> dict[str, Any]:
        with httpx.Client(timeout=20.0) as client:
            response = client.post(f"{self.base_url}/companies/{company_id}/ratios", json=fields)
            response.raise_for_status()
            return response.json()

    def compute_risks(self, company_id: int, fields: dict[str, float]) -> list[dict[str, Any]]:
        with httpx.Client(timeout=20.0) as client:
            response = client.post(f"{self.base_url}/companies/{company_id}/risks", json=fields)
            response.raise_for_status()
            return response.json()

    def run_dcf(self, company_id: int, assumptions: dict[str, Any]) -> dict[str, Any]:
        with httpx.Client(timeout=20.0) as client:
            response = client.post(f"{self.base_url}/companies/{company_id}/dcf", json=assumptions)
            response.raise_for_status()
            return response.json()

    def create_report(self, company_id: int) -> dict[str, Any]:
        payload = {"company_id": company_id, "report_type": "investment_memo"}
        with httpx.Client(timeout=30.0) as client:
            response = client.post(f"{self.base_url}/reports", json=payload)
            response.raise_for_status()
            return response.json()
