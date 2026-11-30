# Financial Analysis Platform

Production-grade financial analysis workspace designed for AI-native product teams building a Bloomberg Lite + AI Financial Analyst experience.

This repository is intentionally **specification-first**. It starts with product, architecture, roadmap, and agent operating rules before implementation, so human teams and coding agents can align on scope, interfaces, quality gates, and delivery sequencing.

## Project Overview

Financial Analysis Platform helps investors, analysts, auditors, and finance professionals:

- upload financial statements and supporting schedules
- normalize and store statement data
- analyze company performance across periods
- compute financial ratios and trend diagnostics
- detect risk signals and anomalies
- run DCF valuation workflows
- generate AI-powered investment and review reports

The target product is a practical middle ground between a spreadsheet-heavy analyst workflow and a full terminal platform: **faster than manual modeling, more auditable than ad hoc AI chat, and simpler than enterprise financial data platforms**.

## Repository Shape

```text
financial-analysis-platform/
├── README.md
├── PRD.md
├── ARCHITECTURE.md
├── ROADMAP.md
├── AGENTS.md
├── backend/
├── frontend/
├── tests/
└── docs/
```

## What This Repository Contains

- `README.md`: product-facing overview and developer entry point
- `PRD.md`: product requirements document with scope, personas, and acceptance criteria
- `ARCHITECTURE.md`: system design for Streamlit, FastAPI, SQLite/PostgreSQL, and AI reasoning services
- `ROADMAP.md`: phased execution plan from upload to AI assurance
- `AGENTS.md`: agent responsibilities for AI-native delivery

## Features

### Analyst Workflow

- Financial statement upload for PDF, Excel, CSV, and structured templates
- Company workspace with reporting-period organization
- Review queue for extracted fields, parser confidence, and validation flags
- Ratio dashboard for profitability, liquidity, leverage, efficiency, and cash metrics
- Multi-period trend analysis with variance explanations
- Risk signal layer with explainable red flags and severity levels
- DCF valuation model with assumptions, scenarios, and sensitivity tables
- AI-generated investment and audit-style reports with citations and caveats

### Platform Capabilities

- File ingestion and normalized financial data model
- Rule-based financial reasoning engine
- AI Analyst engine backed by OpenAI for summary generation and memo drafting
- Reporting engine for Markdown, PDF, and JSON exports
- Auditability for data lineage, assumptions, and generated outputs
- API-first backend for future integrations and automation

## Screenshots

Planned product surfaces:

1. **Upload Workspace**
   - drag-and-drop financial statements
   - extraction status, parser confidence, and validation flags

2. **Company Analysis Dashboard**
   - normalized income statement, balance sheet, cash flow views
   - ratio cards, period-over-period changes, trend charts

3. **Risk & Valuation Workspace**
   - explainable risk signals
   - DCF assumptions, sensitivities, and investment conclusion panel

4. **AI Analyst Report View**
   - generated memo with citations to source data, assumptions, and caveats

Recommended screenshot files once UI exists:

- `docs/screenshots/upload-workspace.png`
- `docs/screenshots/company-analysis-dashboard.png`
- `docs/screenshots/risk-valuation-workspace.png`
- `docs/screenshots/ai-analyst-report.png`

## Architecture Summary

- **Frontend:** `Streamlit`
  - analyst-facing workspace for upload, review, ratios, valuation, and report generation
- **Backend:** `FastAPI`
  - file ingestion, parsing, financial analytics, risk scoring, valuation, and AI orchestration APIs
- **Database:** `SQLite` for MVP, `PostgreSQL` for production scale
- **AI Layer:** `OpenAI` plus a deterministic financial reasoning and validation layer
- **Testing:** unit, integration, scenario, and evaluation tests under `tests/`

High-level flow:

```text
Financial statements
        ↓
Upload + extraction
        ↓
Normalization + validation
        ↓
Ratios + trend analysis + risk signals
        ↓
DCF valuation
        ↓
AI analyst synthesis
        ↓
Reports, dashboards, and API responses
```

## Installation

### Prerequisites

- Python 3.11+
- `pip`
- virtual environment tool (`venv` recommended)

### Initial setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
```

## Development Setup

### Backend (FastAPI skeleton)

```bash
pip install -r backend/requirements.txt
# from repository root so `backend` is importable
set PYTHONPATH=.
uvicorn backend.app.main:app --reload
```

### Frontend (Streamlit skeleton)

```bash
pip install -r frontend/requirements.txt
set PYTHONPATH=.
streamlit run frontend/app.py
```

### Tests

```bash
set PYTHONPATH=.
pytest backend/tests -q
```

### Optional extras for later phases

```bash
pip install openai pypdf pdfplumber openpyxl alembic ruff mypy
```
## Deployment Plan

### MVP deployment

- **Frontend:** Streamlit Community Cloud or containerized Streamlit service
- **Backend:** FastAPI on Render, Railway, Fly.io, or AWS App Runner
- **Database:** SQLite for local/demo; managed PostgreSQL for shared environments
- **Storage:** local filesystem for demo, object storage in production

### Production deployment target

- Streamlit behind authenticated access
- FastAPI container deployed to managed cloud runtime
- PostgreSQL with daily backups
- object storage for uploaded statements and generated reports
- background workers for extraction and report generation
- observability for request tracing, model latency, and job status

### Environment variables

Expected examples:

- `OPENAI_API_KEY`
- `DATABASE_URL`
- `APP_ENV`
- `REPORT_STORAGE_PATH`
- `LOG_LEVEL`

## Delivery Model

This repo is designed for **spec-first AI-native execution**:

1. define the product contract in `PRD.md`
2. define system boundaries in `ARCHITECTURE.md`
3. phase execution in `ROADMAP.md`
4. assign responsibilities in `AGENTS.md`
5. implement backend, frontend, and tests against those contracts

## Future Roadmap

Short version:

1. upload and normalize statements
2. compute ratios and trends
3. detect explainable risks
4. run DCF and scenarios
5. generate AI analyst reports
6. add AI assurance and governance layers

For detailed phase planning, see [`ROADMAP.md`](ROADMAP.md).

## Documentation Index

- Product requirements: [`PRD.md`](PRD.md)
- Architecture design: [`ARCHITECTURE.md`](ARCHITECTURE.md)
- Delivery phases: [`ROADMAP.md`](ROADMAP.md)
- Agent operating model: [`AGENTS.md`](AGENTS.md)

## Guiding Principles

- Specification before implementation
- Explainability over opaque automation
- Deterministic financial calculations where possible
- AI as analyst copilot, not unquestioned authority
- Strong audit trail for data, assumptions, and outputs
- Modular architecture that can scale from solo analyst tool to multi-user platform

## License

Proprietary. See [`LICENSE`](LICENSE).
