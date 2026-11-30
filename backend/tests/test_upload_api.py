"""API integration tests for Phase 1 upload workflow."""

from __future__ import annotations

from pathlib import Path

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
FIXTURES = Path(__file__).parent / "fixtures"


def test_upload_csv_creates_company_workspace_and_statements(client: TestClient) -> None:
    files = {
        "file": ("financials.csv", (DATA_DIR / "financials.csv").read_bytes(), "text/csv"),
    }
    data = {"company_name": "Northwind Analytics"}
    response = client.post("/api/v1/uploads", files=files, data=data)
    assert response.status_code == 200, response.text
    payload = response.json()
    assert payload["status"] in {"parsed", "needs_review"}
    assert payload["company_id"] is not None
    assert len(payload["statement_ids"]) == 8

    detail = client.get(f"/api/v1/uploads/{payload['upload_id']}")
    assert detail.status_code == 200
    body = detail.json()
    assert body["parser_name"] == "csv_wide_period"
    assert body["confidence"] is not None
    assert isinstance(body["issues"], list)

    statements = client.get(f"/api/v1/companies/{payload['company_id']}/statements")
    assert statements.status_code == 200
    statement_payload = statements.json()
    assert statement_payload["meta"]["count"] == 8
    first = statement_payload["statements"][0]
    assert "revenue" in first["fields"]


def test_upload_json_and_patch_statement(client: TestClient) -> None:
    files = {
        "file": (
            "sample_statement.json",
            (FIXTURES / "sample_statement.json").read_bytes(),
            "application/json",
        ),
    }
    response = client.post("/api/v1/uploads", files=files, data={})
    assert response.status_code == 200, response.text
    payload = response.json()
    company_id = payload["company_id"]
    statement_id = payload["statement_ids"][0]

    patch = client.patch(
        f"/api/v1/companies/{company_id}/statements/{statement_id}",
        json={
            "fields": {
                "revenue": 1900000,
                "cost_of_revenue": 690000,
                "operating_expenses": 480000,
                "net_income": 372000,
                "current_assets": 1205000,
                "current_liabilities": 568000,
                "total_assets": 2930000,
                "total_liabilities": 1055000,
            },
            "status": "accepted",
        },
    )
    assert patch.status_code == 200, patch.text
    updated = patch.json()
    assert updated["status"] == "accepted"
    assert updated["fields"]["revenue"] == 1900000
    assert updated["confidence"] == 1.0


def test_upload_unsupported_extension_fails_cleanly(client: TestClient) -> None:
    files = {"file": ("notes.txt", b"hello", "text/plain")}
    response = client.post("/api/v1/uploads", files=files, data={"company_name": "X"})
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "failed"
    detail = client.get(f"/api/v1/uploads/{payload['upload_id']}").json()
    assert any(issue["severity"] == "error" for issue in detail["issues"])
