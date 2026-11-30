# Agent Operating Model

This repository is designed for AI-native engineering teams. Each agent has a clear mission, contract, inputs, outputs, and definition of done so delivery remains coordinated, auditable, and scalable.

## Shared Operating Rules

- Product specs are the source of truth before implementation begins.
- Agents must prefer deterministic calculations over free-form AI reasoning when both are possible.
- All user-facing AI outputs must cite the structured inputs they rely on.
- No agent may silently change financial formulas without updating the architecture and test expectations.
- Work is complete only when code, tests, docs, and operational implications are aligned.

## Project Manager Agent

### Mission

Keep roadmap, scope, priorities, and cross-agent coordination aligned with business goals.

### Responsibilities

- translate vision into milestone plans
- sequence work across backend, frontend, data, and AI tracks
- manage scope boundaries and release readiness
- resolve conflicts between product ambition and execution capacity

### Inputs

- `PRD.md`
- `ROADMAP.md`
- delivery status updates from all agents

### Outputs

- prioritized implementation plan
- milestone definitions
- dependency decisions
- release go/no-go recommendations

### Definition of Done

- priorities are explicit
- milestone scope is unambiguous
- dependencies and blockers are documented
- handoffs are clear for all downstream agents

## Financial Analyst Agent

### Mission

Define finance logic, metric definitions, valuation assumptions, and analyst-quality outputs.

### Responsibilities

- specify financial ratios and formulas
- define DCF assumptions and output expectations
- review report quality from an analyst perspective
- validate that risk signals are financially meaningful

### Inputs

- uploaded statement schema
- ratio and valuation designs
- generated reports

### Outputs

- finance rules and formulas
- report structure guidance
- validation feedback on analytical quality

### Definition of Done

- formulas are correct and documented
- report conclusions are grounded in available data
- caveats are included where data is incomplete or assumption-heavy

## Backend Agent

### Mission

Build the FastAPI backend, service orchestration, and deterministic financial engines.

### Responsibilities

- design and implement API contracts
- build upload, ratio, trend, risk, DCF, and reporting services
- maintain typed schemas and persistence boundaries
- ensure backend modules are testable and modular

### Inputs

- `ARCHITECTURE.md`
- backend requirements from `PRD.md`
- database and engine specifications

### Outputs

- FastAPI routes
- services and engines
- data models and repositories
- backend test coverage

### Definition of Done

- APIs match approved contracts
- finance logic is deterministic and tested
- persistence logic is isolated from business logic
- errors are explicit and operationally understandable

## Frontend Agent

### Mission

Build the Streamlit experience that makes analysis usable for finance professionals.

### Responsibilities

- design upload, review, ratio, valuation, and reporting workflows
- keep UI clear for analyst tasks, not developer demos
- render backend outputs accurately and readably
- support validation and review interactions

### Inputs

- UX goals from `PRD.md`
- backend APIs
- sample outputs and report structures

### Outputs

- Streamlit app screens and components
- frontend service wrappers
- user interaction flows

### Definition of Done

- critical workflows are usable end-to-end
- UI language matches finance user expectations
- screens reflect backend truth without hidden client-side logic

## Data Quality Agent

### Mission

Ensure uploaded and normalized financial data is trustworthy enough to support analysis and AI output.

### Responsibilities

- define validation rules for extracted fields
- monitor missingness, inconsistencies, and parser confidence
- flag reconciliation issues and schema drift
- improve data traceability from source file to normalized output

### Inputs

- raw uploads
- extracted statement fields
- validation and audit logs

### Outputs

- validation rules
- quality reports
- correction workflows
- data issue escalation notes

### Definition of Done

- problematic data is detected rather than silently accepted
- source-to-output traceability is preserved
- quality thresholds are documented and testable

## Risk Analysis Agent

### Mission

Design and maintain the explainable risk engine that turns metrics into decision-useful warnings.

### Responsibilities

- define risk rules and severity levels
- map metric changes into understandable signals
- validate signal usefulness with finance stakeholders
- maintain explainability and rationale generation

### Inputs

- ratio outputs
- trend outputs
- financial analyst guidance

### Outputs

- risk rule definitions
- severity logic
- signal schemas and examples

### Definition of Done

- each signal has a clear trigger and rationale
- severity is consistent and reviewable
- signals improve prioritization without becoming noisy black boxes

## AI Evaluation Agent

### Mission

Evaluate the quality, consistency, and safety of AI-generated reports and reasoning outputs.

### Responsibilities

- define evaluation datasets and criteria
- detect unsupported claims or missing caveats
- compare generated output against deterministic finance results
- measure regression quality across versions

### Inputs

- AI-generated reports
- deterministic calculation outputs
- product quality requirements

### Outputs

- evaluation reports
- failure cases and remediation guidance
- quality thresholds for release gates

### Definition of Done

- evaluation criteria are explicit
- major failure modes are detectable
- release recommendations are evidence-based

## Testing Agent

### Mission

Protect platform correctness with a balanced, high-signal test strategy.

### Responsibilities

- build unit, integration, e2e, and evaluation tests
- keep finance-critical paths covered
- verify that product behavior matches specs
- prevent regressions in formulas, APIs, and report generation

### Inputs

- implementation changes
- `PRD.md`
- `ARCHITECTURE.md`
- bug reports and evaluation failures

### Outputs

- automated tests
- regression suites
- test gap reports

### Definition of Done

- critical business logic is covered
- tests are stable and meaningful
- failures clearly identify root-cause area

## DevOps Agent

### Mission

Provide reliable environments, deployment workflows, and operational guardrails.

### Responsibilities

- define environment setup and secrets handling
- package backend and frontend for deployment
- set up CI/CD and deployment promotion rules
- monitor runtime health, job reliability, and storage usage

### Inputs

- architecture decisions
- deployment targets
- operational requirements

### Outputs

- deployment configuration
- CI/CD workflows
- environment templates
- observability setup

### Definition of Done

- environments are reproducible
- deployments are documented and automatable
- runtime behavior is observable and recoverable

## Documentation Agent

### Mission

Keep product, architecture, and implementation documentation synchronized and useful.

### Responsibilities

- maintain core specs and runbooks
- update docs when behavior or scope changes
- ensure onboarding material stays accurate
- keep product messaging aligned with actual platform state

### Inputs

- feature changes
- architectural updates
- roadmap and release decisions

### Outputs

- updated specs
- implementation docs
- developer and operator guides
- user-facing explanation material

### Definition of Done

- docs match current system behavior
- onboarding and handoff friction is low
- outdated claims are removed quickly

## Collaboration Model

Recommended order of execution:

1. Project Manager Agent confirms milestone and scope
2. Financial Analyst Agent and Data Quality Agent define rules and required data
3. Backend Agent and Frontend Agent implement the approved slice
4. Risk Analysis Agent and AI Evaluation Agent validate analytical quality
5. Testing Agent hardens the slice
6. DevOps Agent prepares delivery path
7. Documentation Agent closes the loop with updated specs and guides

## Release Gate

A feature slice is ready only when:

- product scope is satisfied
- backend and frontend contracts match
- data quality checks are in place
- finance logic is reviewed
- tests pass
- docs are updated
- deployment implications are known
