# Architecture

## Purpose

This document defines the system architecture for Financial Analysis Platform, a production-grade but MVP-conscious financial analysis product built with Streamlit, FastAPI, SQLite, PostgreSQL, and OpenAI-backed reasoning services.

## Technology Stack

### Frontend

- **Framework:** Streamlit
- **Purpose:** rapid analyst-facing workspace for upload, review, analysis, valuation, and report generation
- **Why Streamlit:** fast iteration, strong Python-native integration, good fit for analytical workflows and internal tools

### Backend

- **Framework:** FastAPI
- **Purpose:** API layer for ingestion, parsing, calculations, report generation, and AI orchestration
- **Why FastAPI:** strong typing, async support, excellent OpenAPI generation, and easy service modularization

### Database

- **MVP:** SQLite
- **Future:** PostgreSQL
- **Why this split:** SQLite minimizes setup cost and accelerates early development; PostgreSQL supports concurrency, durability, and future multi-user collaboration

### AI Layer

- **Provider:** OpenAI
- **Purpose:** report drafting, reasoning support, variance summarization, and analyst workflow acceleration
- **Guardrail model:** deterministic financial reasoning engine validates calculations and constrains AI summaries to structured inputs

## Architectural Principles

- spec-first before implementation-first
- deterministic finance engines before narrative AI
- explicit boundaries between ingestion, analytics, valuation, and reporting
- explainability over opaque scoring
- migration path from single-user local app to production service

## Proposed Directory Structure

```text
financial-analysis-platform/
├── README.md
├── PRD.md
├── ARCHITECTURE.md
├── ROADMAP.md
├── AGENTS.md
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   └── schemas/
│   │   ├── services/
│   │   ├── engines/
│   │   │   ├── upload_engine/
│   │   │   ├── ratio_engine/
│   │   │   ├── trend_engine/
│   │   │   ├── risk_engine/
│   │   │   ├── dcf_engine/
│   │   │   ├── ai_analyst_engine/
│   │   │   └── reporting_engine/
│   │   ├── db/
│   │   ├── models/
│   │   ├── repositories/
│   │   ├── workers/
│   │   └── core/
│   └── tests/
├── frontend/
│   ├── app.py
│   ├── pages/
│   ├── components/
│   ├── services/
│   └── state/
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── e2e/
│   └── eval/
└── docs/
    ├── screenshots/
    ├── api/
    └── decisions/
```

## Major Modules

### 1. Upload Engine

**Responsibilities**
- receive statement uploads
- identify file type and parsing strategy
- extract structured financial fields
- emit confidence scores and validation issues

**Inputs**
- PDF, Excel, CSV, structured JSON

**Outputs**
- raw upload record
- extracted financial fields
- parsing confidence
- validation queue items

### 2. Ratio Engine

**Responsibilities**
- compute standard financial ratios from normalized data
- expose metric formulas and source references
- support reproducible calculations across periods

**Example outputs**
- gross margin
- operating margin
- net margin
- current ratio
- quick ratio
- debt ratio
- cash conversion indicators

### 3. Trend Analysis Engine

**Responsibilities**
- compare line items and ratios across periods
- highlight material increases, decreases, and instability
- summarize what changed and where analysts should investigate

### 4. Risk Engine

**Responsibilities**
- detect rule-based risk signals
- assign severity levels
- attach rationale, source metrics, and review recommendations

**Example signal families**
- liquidity stress
- leverage deterioration
- margin compression
- earnings quality concern
- unusual period-over-period jumps

### 5. DCF Engine

**Responsibilities**
- manage assumptions
- project cash flows
- discount value streams
- generate enterprise value, equity value, and sensitivity outputs

**Features**
- base / upside / downside cases
- WACC and terminal-growth sensitivity
- assumption traceability

### 6. AI Analyst Engine

**Responsibilities**
- generate investment-style and audit-style summaries
- convert structured analysis into readable reports
- preserve source grounding and caveats

**Guardrails**
- no direct calculation delegation to the LLM when deterministic engine exists
- summaries generated only from structured backend outputs
- include disclosure of assumptions and limits

### 7. Reporting Engine

**Responsibilities**
- assemble analyst-ready outputs
- export Markdown, PDF, and JSON artifacts
- persist report metadata and generation timestamps

## Frontend Architecture

Streamlit acts as the analyst workspace, not just a thin demo.

### Main views

- Upload Workspace
- Company Analysis Dashboard
- Risk & Valuation Workspace
- AI Analyst Report View
- Admin / Validation Queue (future)

### Frontend responsibilities

- manage file upload flow
- display parsed statement data
- show ratio and trend outputs
- collect DCF assumptions from users
- request AI report generation
- render export and download actions

Frontend should avoid implementing financial logic locally. It should call backend APIs and display typed results.

## Backend Architecture

FastAPI owns orchestration, storage access, and engine execution.

### Layers

1. **Routes**
   - define HTTP contracts
   - perform request validation

2. **Services**
   - coordinate engines and repositories
   - manage workflow sequencing

3. **Engines**
   - encapsulate deterministic business logic
   - keep finance calculations testable and reusable

4. **Repositories**
   - abstract persistence
   - isolate SQLite/PostgreSQL differences

5. **Workers**
   - future background tasks for heavy parsing and report generation

## API Design

### Core endpoints

#### Upload
- `POST /api/v1/uploads`
- `GET /api/v1/uploads/{upload_id}`

#### Companies
- `GET /api/v1/companies`
- `GET /api/v1/companies/{company_id}`

#### Statements
- `GET /api/v1/companies/{company_id}/statements`
- `PATCH /api/v1/companies/{company_id}/statements/{statement_id}`

#### Ratios and trends
- `GET /api/v1/companies/{company_id}/ratios`
- `GET /api/v1/companies/{company_id}/trends`

#### Risks
- `GET /api/v1/companies/{company_id}/risks`

#### DCF
- `POST /api/v1/companies/{company_id}/dcf`
- `GET /api/v1/companies/{company_id}/dcf/{valuation_id}`

#### Reports
- `POST /api/v1/companies/{company_id}/reports`
- `GET /api/v1/reports/{report_id}`
- `GET /api/v1/reports/{report_id}/download`

### API response design principles

- typed schemas for all request and response bodies
- explicit status fields for async-capable workflows
- traceable IDs for uploads, companies, valuations, and reports
- machine-readable errors for parser and validation failures

## Database Design

### SQLite in MVP

SQLite will support:
- local development
- demo usage
- single-user workflows
- minimal operational overhead

### PostgreSQL in future

PostgreSQL will support:
- concurrent users
- more robust indexing and query performance
- row-level ownership and collaboration
- background job coordination

### Core tables (conceptual)

- `companies`
- `uploads`
- `statements`
- `statement_line_items`
- `ratio_results`
- `trend_results`
- `risk_signals`
- `dcf_runs`
- `dcf_assumptions`
- `reports`
- `report_artifacts`
- `audit_events`

## Data Flow

```text
User uploads statement
        ↓
Upload Engine stores file metadata
        ↓
Parser extracts structured fields
        ↓
Validation layer flags low-confidence data
        ↓
Normalized data saved to database
        ↓
Ratio Engine computes metrics
        ↓
Trend Analysis Engine compares periods
        ↓
Risk Engine emits explainable signals
        ↓
DCF Engine computes valuation outputs
        ↓
AI Analyst Engine drafts narrative summary
        ↓
Reporting Engine generates export artifacts
        ↓
Frontend displays analysis and downloads
```

## Security Considerations

### Data protection

- store secrets in environment variables only
- avoid logging full document contents by default
- separate uploaded file storage from public app assets
- encrypt production database backups

### Access control

- authenticated access for production deployment
- company/report ownership model for shared environments
- audit logging for report generation and assumption changes

### AI safety

- AI outputs must not overwrite deterministic calculations
- generated reports must identify assumptions and caveats
- prompts should use structured backend payloads, not raw user text alone
- sensitive documents should not be sent to third-party models without policy approval

## Scaling Plan

### Phase 1: MVP

- Streamlit + FastAPI + SQLite
- single deployment unit
- local or low-volume hosted usage

### Phase 2: Early production

- PostgreSQL migration
- object storage for uploads and generated reports
- background workers for parsing and report generation
- caching for common dashboards and repeated reports

### Phase 3: Team platform

- role-based access control
- portfolio workspaces
- report templates by user type
- queue prioritization and observability dashboards

### Phase 4: AI assurance

- consistency checks between deterministic outputs and AI text
- reference validation
- regression evaluation suite for report quality and finance correctness

## Operational Observability

Recommended production telemetry:

- request latency
- parsing success rate
- field extraction confidence distribution
- report generation latency
- AI token usage and failure rate
- evaluation pass/fail rates for AI reports

## Implementation Guidance

This architecture is intentionally modular so teams can build in vertical slices:

1. upload + normalized storage
2. ratios + trend outputs
3. risk signals
4. DCF
5. AI reports
6. assurance and governance

The frontend should stay thin on business logic, and the backend should keep finance-critical engines deterministic and independently testable.
