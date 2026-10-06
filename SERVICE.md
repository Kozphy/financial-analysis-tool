# Service: Financial Analysis Automation

## Problem I solve

"We spend too much time manually analyzing financial statements and investment scenarios."

Spreadsheet analysis mixes reported facts with assumptions, breaks when someone edits a formula,
and is hard for a reviewer to reproduce. Each new company or quarter repeats the same manual work.

## Deliverables

| Deliverable | What you receive |
|---|---|
| Financial statement analysis | Margins, cash conversion and mix computed from reported line items, with the source line for each number |
| Cash bridge | Free-cash-flow proxy (CFO − capex) and net cash / net debt bridge, with every input labelled reported or assumed |
| DCF model | Explicit cash-flow growth path, WACC and terminal growth as named, changeable assumptions |
| Sensitivity analysis | WACC × terminal-growth grid and downside / base / upside cases |
| Risk signals | Rule-based flags (concentration, terminal-value dependence, leverage, cash-conversion breaks) with the driver for each |
| Monitoring logic | A small set of explainable actions (for example Hold / Review / Engage / Reduce) and the thresholds that trigger them |
| Auditable decision report | A memo that separates facts, assumptions and judgement, plus a JSONL log of each automated decision |
| Tests | Headline numbers locked in automated tests, so a later change that moves them fails loudly |

## Typical scope

| Level | Scope | Indicative price |
|---|---|---|
| **Quick analysis** | One company, one period, from published statements: cash bridge, DCF and sensitivity grid in a short memo | US$49–99 |
| **Professional analysis** | Up to three companies or periods, risk signals, scenario cases, diligence gap list, decision memo | US$199–299 |
| **Implementation** | The workflow adapted to your data format and run as a repeatable script or small API, with tests and a handover session | From US$499 |

Prices are indicative. Final scope depends on the number of companies and periods, data format and
quality, how much of the model exists already, and access requirements. A fixed quote is agreed
before work starts.

## Example output

[`docs/sample-report.md`](docs/sample-report.md) summarises the Apple FY2025 case in this
repository: built from Apple's **published** FY2025 statements with **illustrative analyst
assumptions**. It is a portfolio example, not a client engagement and not investment advice. The
full memo is [`case_studies/apple_fy2025.md`](case_studies/apple_fy2025.md).

## What I need from you

- The companies and periods, and the decision the analysis supports (for example a monitoring review or a screening shortlist).
- The source data: published filings, or an export of your statements (CSV or Excel).
- Your house assumptions if you have them (discount rate policy, growth conventions, thresholds).

Do not send material non-public information unless we have a written confidentiality agreement.

## Process

1. **Fit check:** confirm the question and the data available.
2. **Scope:** agree companies, periods, outputs and price.
3. **Evidence:** load reported facts and record their source.
4. **Analysis:** bridges, valuation, sensitivity and risk signals.
5. **Recommendation:** decision memo with facts, assumptions and judgement separated.
6. **Implementation (optional):** turn the workflow into a repeatable tool on your data.
7. **Verification:** tests that lock the headline numbers; re-run on the next period.

## Limitations

- This is analysis tooling and engineering work. It is **not investment advice**, a price target, an
  audit opinion or regulatory reporting, and I am not acting as a registered investment adviser.
- Public filings support a starting view only; commercial, legal and quality-of-earnings diligence
  need management access and are outside a public-data analysis.
- The cash-flow measure is a CFO − capex proxy unless a full unlevered free-cash-flow build is scoped.

## Contact

- Open an **Audit request** on GitHub: <https://github.com/Kozphy/Kozphy/issues/new?template=audit-request.yml>
  (the request is public, so do not include confidential details).
- Portfolio: <https://kozphy.github.io>
