# Backend Workspace

FastAPI application for Financial Analysis Platform.

## Phase 1 capabilities

- Upload PDF / CSV / Excel / JSON statements
- Normalize into core financial fields
- Persist company + statement rows in SQLite
- Return extraction confidence and validation issues
- Accept manual statement corrections via PATCH

## Run locally

```bash
pip install -r backend/requirements.txt
set PYTHONPATH=.
uvicorn backend.app.main:app --reload
```

API base path: `/api/v1`

### Key endpoints

- `POST /api/v1/uploads`
- `GET /api/v1/uploads/{upload_id}`
- `GET /api/v1/companies/{company_id}/statements`
- `PATCH /api/v1/companies/{company_id}/statements/{statement_id}`

## Tests

```bash
set PYTHONPATH=.
pytest backend/tests -q
```
