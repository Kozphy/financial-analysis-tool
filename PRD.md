# Product Requirements Document

## Product Name

Financial Analysis Platform

## Vision

Build a Bloomberg Lite + AI Financial Analyst platform that helps investors, analysts, auditors, and finance professionals upload financial statements, analyze company performance, generate financial ratios, detect risk signals, perform DCF valuation, and produce AI-assisted investment reports.

## Problem Statement

Financial analysis today is fragmented across spreadsheets, PDF statements, manual note-taking, and disconnected AI chats. Analysts waste time re-entering data, reconciling numbers across periods, and rewriting the same narrative insights for each company review. Existing workflows are often hard to audit, difficult to reproduce, and too brittle for collaborative decision-making.

The platform should reduce manual analytical work while preserving rigor, traceability, and explainability. It must support professional finance workflows where users need to trust calculations, inspect assumptions, and verify how AI-generated conclusions were formed.

## Target Users

- Public equity analysts
- Private equity and venture investment associates
- Corporate finance teams
- Audit and diligence teams
- FP&A professionals
- Independent investors and advisors
- Finance students and early-career analysts using professional-grade workflows

## Primary User Personas

### 1. Investment Analyst Irene

- Works on public company coverage
- Uploads 10-K, annual reports, and management commentary
- Needs ratio analysis, trend interpretation, DCF, and memo generation
- Cares about speed, comparability, and explainability

### 2. PE Associate Paul

- Screens opportunities and builds quick investment views
- Wants normalized financials, risk flags, and scenario valuation
- Needs a concise investment memo with assumptions and diligence gaps
- Cares about investment relevance more than accounting detail alone

### 3. Audit Manager Asha

- Reviews statements and reconciliations
- Needs traceability from uploaded source to calculated output
- Wants anomaly detection and documented caveats
- Cares about auditability and control evidence

### 4. FP&A Lead Fiona

- Tracks company performance over time
- Wants trend, margin, liquidity, and cash flow analysis
- Needs reusable reporting, not one-off spreadsheets
- Cares about consistency and internal communication speed

## Business Goals

1. Reduce time from raw financial statements to usable analysis.
2. Create a reusable financial analysis workflow that scales beyond spreadsheets.
3. Make AI-generated investment reports auditable and grounded in source data.
4. Establish a modular architecture that supports MVP launch with low infrastructure cost.
5. Build a platform foundation suitable for paid analyst tooling, diligence support, or team collaboration.

## Success Metrics

### Product metrics

- Median time from upload to first usable analysis under 5 minutes for supported formats
- At least 80% of core financial fields extracted without manual correction on supported templates
- At least 90% of ratio outputs reproducible from normalized source data
- AI report generation time under 30 seconds for a standard company workspace
- At least 70% of uploaded companies proceed to viewed report or downloaded output

### User outcome metrics

- 50% reduction in analyst time spent on manual ratio preparation
- 50% reduction in time spent building a first-pass investment summary
- Fewer reconciliation defects between uploaded data and generated analysis

### Quality metrics

- Zero silent calculation failures in tested financial engines
- 100% traceability for memo headline numbers to source data and assumptions
- All AI report outputs include caveats and source references

## Core Features

1. Financial statement upload and parsing
2. Statement normalization and data validation
3. Ratio analysis engine
4. Trend analysis engine
5. Risk signal engine
6. DCF valuation engine
7. AI analyst report generation
8. Reporting and export engine
9. Assumption management and audit trail

## Non-Goals

- Real-time market data terminal in MVP
- Broker execution or portfolio trading
- Full ERP integration in MVP
- Multi-tenant enterprise permissions in MVP
- OCR support for every document layout from day one
- Autonomous investment decisions without human review

## MVP Scope

The MVP focuses on a single-user or small-team workflow with:

- manual upload of financial statements
- structured parsing for common document formats
- normalized storage in SQLite
- core financial ratios
- trend analysis across periods
- explainable risk signal generation
- base DCF modeling with scenario sensitivity
- AI-generated report draft with citations and caveats
- Streamlit frontend and FastAPI backend

## Version 1 Requirements

### User-facing

- Upload one or more statements for a company
- View normalized statement tables
- Inspect extraction confidence and manual validation needs
- Compute standard financial ratios automatically
- Compare performance across periods
- View detected risk signals with explanations
- Enter DCF assumptions and generate output tables
- Generate and export AI investment report draft

### Operational

- Persist uploaded files and normalized financial data
- Log calculation inputs and assumptions
- Store generated reports and timestamps
- Support deterministic re-run of calculations for the same dataset

## Version 2 Requirements

- PostgreSQL migration for multi-user collaboration
- Team workspaces and role-based access
- Background processing queues for large uploads
- Improved parser coverage and OCR-assisted extraction
- Comparable company screening and benchmarking
- Portfolio view across multiple companies
- AI assurance layer for hallucination checks, consistency checks, and policy validation
- Scheduled report refreshes and alerts

## Acceptance Criteria

### Upload and normalization

- Users can upload supported file types and receive a status result
- Parsed fields are mapped into a normalized schema
- Missing or low-confidence fields are clearly flagged for review

### Ratio analysis

- Users can see calculated profitability, liquidity, leverage, efficiency, and cash metrics
- Users can inspect the formula basis for each metric
- Metric values are reproducible from stored statement data

### Trend analysis

- Users can compare metrics across periods and companies where applicable
- Significant deltas are surfaced in a readable way
- Trend outputs include enough context to explain the movement

### Risk analysis

- Risk signals include severity, rationale, and linked metric drivers
- No signal is emitted without a deterministic rule or traceable model output

### DCF valuation

- Users can set and revise assumptions
- Base, upside, and downside valuation outputs are generated
- Sensitivity tables render correctly and can be exported

### AI reports

- Reports summarize performance, risks, and valuation
- Reports cite the data and assumptions used
- Reports include caveats and are marked as analyst-assist output

## Functional Requirements

### Upload Engine

- Accept PDF, XLSX, CSV, and structured JSON inputs
- Store original upload metadata
- Trigger parsing workflow
- Return processing status and validation flags

### Ratio Engine

- Compute gross margin, operating margin, net margin
- Compute current ratio, quick ratio, debt ratio
- Compute interest coverage and cash conversion indicators where data exists
- Expose formulas and source fields used

### Trend Analysis Engine

- Compare line items across periods
- Highlight growth, contraction, and volatility patterns
- Generate narrative summaries for major changes

### Risk Engine

- Detect liquidity, leverage, margin compression, cash deterioration, and anomaly signals
- Support severity labels and rationale strings
- Persist signal history by company and period

### DCF Engine

- Support revenue growth, margin, tax, capex, D&A, and discount-rate assumptions
- Generate projected cash flows
- Generate enterprise value, equity value, and per-share value
- Produce sensitivity matrix outputs

### AI Analyst Engine

- Generate investment summaries grounded in normalized data
- Produce sections for company performance, risk, valuation, and caveats
- Separate deterministic calculations from AI-written narrative

### Reporting Engine

- Export Markdown, PDF, and JSON reports
- Preserve report metadata, generation timestamp, and input references
- Support downloadable memo-like presentation

## Non-Functional Requirements

### Reliability

- Financial calculations must be deterministic and testable
- Parsing failures must degrade gracefully with clear user feedback

### Performance

- Standard company analysis should complete within acceptable interactive latency
- Long-running parsing or report jobs should be queueable in future phases

### Security

- Protect uploaded statements and generated reports
- Store secrets outside source control
- Support authenticated access for production environments

### Maintainability

- Modular services with clear engine boundaries
- Typed interfaces between frontend, backend, and AI layers
- Clear documentation and test coverage expectations

### Auditability

- Every generated report must reference the dataset and assumptions used
- Derived outputs must be reproducible from stored inputs
- AI outputs must be clearly labeled as generated summaries

### Scalability

- MVP can run on SQLite and a single app instance
- Architecture must allow migration to PostgreSQL, object storage, and worker queues without major rewrites
