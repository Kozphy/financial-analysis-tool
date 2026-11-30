# Roadmap

## Phase 1 - Financial Statement Upload

**Status:** Implemented in `backend/` + `frontend/` (MVP)

### Objectives

- establish the product's ingest path
- support upload of core financial statement files
- parse and normalize the minimum viable financial dataset
- create a validation workflow for incomplete or low-confidence extraction

### Deliverables

- Streamlit upload workspace with confidence / issue review
- FastAPI upload + statement endpoints (`POST/GET /uploads`, `GET/PATCH .../statements`)
- file metadata storage under `storage/uploads`
- first-pass parsers for PDF, CSV, Excel, and JSON
- normalized company and statement schema in SQLite
- extraction confidence and validation issue model

### Success Criteria

- users can upload supported files successfully
- at least one company workspace can be created from uploaded statements
- extracted data is stored in normalized form
- low-confidence fields are surfaced to the user instead of silently accepted

### Risks

- document format variability is larger than expected
- parser quality may be too weak without template constraints
- low-confidence handling may slow down user adoption if UX is poor

## Phase 2 - Ratio Analysis

### Objectives

- transform normalized statements into immediately useful financial metrics
- establish trusted deterministic finance calculations
- provide a first analyst dashboard users can rely on

### Deliverables

- ratio engine for profitability, liquidity, leverage, and efficiency
- ratio API endpoints
- Streamlit ratio dashboard
- formula reference and source field mapping
- unit tests for metric correctness

### Success Criteria

- users can calculate ratios from uploaded data without manual spreadsheets
- each metric can be traced back to source fields
- engine outputs are deterministic and test-covered

### Risks

- missing line items may reduce metric availability
- formula disagreements across finance teams may require configurable definitions

## Phase 3 - Risk Analysis

### Objectives

- convert raw financial outputs into explainable risk signals
- help users prioritize review instead of manually scanning every ratio
- establish a reusable alerting and monitoring foundation

### Deliverables

- rule-based risk engine
- severity model and rationale strings
- risk API endpoints
- risk panel in Streamlit
- signal persistence and history model
- scenario test coverage for false positives and edge cases

### Success Criteria

- major financial deterioration patterns are surfaced automatically
- signals are explainable and tied to underlying metrics
- users can distinguish informational, medium, and high-severity issues

### Risks

- overly simplistic rules may generate noisy alerts
- insufficient explainability may reduce trust even if detection is useful

## Phase 4 - DCF Model

### Objectives

- add valuation capabilities without sacrificing auditability
- enable users to go from statements to investment-style valuation
- separate deterministic calculation from assumption management

### Deliverables

- DCF engine
- assumption input model
- base / upside / downside support
- WACC and terminal-growth sensitivity tables
- valuation API endpoints
- valuation workspace in Streamlit
- exportable valuation artifacts

### Success Criteria

- users can generate base and scenario valuations from uploaded company data
- sensitivity outputs are readable and reproducible
- assumptions are stored and traceable

### Risks

- incomplete statement data may require too many manual assumptions
- users may confuse model output with investment recommendation if caveats are weak

## Phase 5 - AI Analyst Reports

### Objectives

- convert structured outputs into high-utility written analysis
- reduce time spent drafting first-pass memos and summaries
- maintain traceability between calculations and narrative

### Deliverables

- AI Analyst engine using OpenAI
- report generation endpoint
- report preview and export in Streamlit
- templates for investment-style and audit-style summaries
- citation and caveat injection rules
- evaluation test set for report quality

### Success Criteria

- users can generate a coherent first-pass report from structured data
- reports clearly separate facts, assumptions, and interpretation
- generated text references the relevant metrics and risk outputs

### Risks

- hallucinated statements may undermine trust
- prompt design may overfit to one report style
- latency or token cost may exceed acceptable limits

## Phase 6 - AI Assurance Layer

### Objectives

- make AI-generated outputs safer, more reliable, and more enterprise-ready
- build confidence for analyst review, audit review, and internal sign-off
- add policy and consistency checks before outputs are finalized

### Deliverables

- consistency validator between deterministic outputs and AI narrative
- report quality scoring framework
- policy checks for unsupported claims, uncited outputs, and missing caveats
- regression evaluation suite
- audit event logging for report generation and review actions
- dashboard for evaluation and assurance results

### Success Criteria

- AI reports fail safely when inconsistencies are detected
- confidence in generated outputs improves with measurable evaluation scores
- platform has a documented review path suitable for professional teams

### Risks

- assurance layer may become too heavy for MVP workflows
- evaluation metrics may lag behind real user quality expectations
- strict validation may block useful drafts if thresholds are poorly tuned

## Cross-Phase Dependencies

- Phase 2 depends on Phase 1 normalized statement schema
- Phase 3 depends on ratio and trend outputs from Phases 1 and 2
- Phase 4 depends on reliable financial data and assumption storage
- Phase 5 depends on deterministic outputs from earlier phases
- Phase 6 depends on report generation and audit infrastructure

## Release Philosophy

- ship vertical slices, not isolated technical parts
- keep deterministic finance outputs ahead of AI-generated narrative
- favor user trust and auditability over feature count
- maintain a clear path from internal demo tool to production service
