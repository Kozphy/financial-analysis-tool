# Sample report: Financial Analysis Automation (underwriting pack)

> **PORTFOLIO EXAMPLE, NOT A CLIENT ENGAGEMENT.** Reported figures come from Apple's published FY2025
> consolidated financial statements (source in
> [`case_studies/apple_fy2025.md`](../case_studies/apple_fy2025.md), Appendix A). Growth path, WACC
> and terminal growth are **illustrative analyst assumptions**. This is not investment advice, not a
> price target and not a recommendation to transact in any security.
>
> Every headline number below is checked by `pytest tests/test_case_study.py -q`.

## 1. Executive summary

**Stance: Watch.** Cash generation and net cash are strong on reported numbers, but about 78% of
base-case enterprise value comes from the terminal value, so the result depends heavily on two
assumptions. Public data alone does not close the commercial and geographic questions.

| Output | Value |
|---|---:|
| Base case (8.0% WACC, 2.5% terminal growth) | **$143.49** per share |
| Downside (9.0% WACC, 2.0% terminal growth) | **$114.84** per share |
| Upside corner (7.0% WACC, 3.0% terminal growth) | **$193.47** per share |
| Free-cash-flow proxy (CFO − capex) | $98,767M |
| Net debt | −$33,763M (net cash) |

## 2. Scope

- **Company and period:** Apple, fiscal year 2025, from published statements only.
- **Included:** statement analysis, cash bridge, DCF, sensitivity grid, risk signals, monitoring stance, diligence gap list.
- **Excluded:** quality-of-earnings adjustments, working-capital analysis, a full debt-like bridge, live peer comparables, any non-public information.

## 3. Evidence

| Evidence | Location |
|---|---|
| Reported inputs (machine-readable) | [`data/apple_fy2025_case.csv`](../data/apple_fy2025_case.csv) |
| Assumptions, labelled reported / model choice / analyst | memo Appendix B |
| Tests that lock each headline number | [`tests/test_case_study.py`](../tests/test_case_study.py) |
| Decision log format (JSONL: decision, drivers, rationale, policy version) | `financial_analysis_tool/decision_audit.py` |

## 4. Findings

| # | Finding | Evidence | Severity |
|---|---|---|---|
| F1 | ~78% of base-case enterprise value sits in the terminal value | PV of terminal value ≈ $1,621.4B (77.7% of EV) | High |
| F2 | Value moves by tens of dollars per share across reasonable assumptions | Grid below: $114.84 to $193.47 | High |
| F3 | Greater China is 15.5% of sales | Segment revenue $64,377M of $416,161M | Medium |
| F4 | Model freezes year-end share count; buybacks change per-share value | 14,773.26M shares, reported | Medium |
| F5 | Cash measure is a proxy, not full unlevered free cash flow | CFO − capex; no tax, NWC or lease adjustments | Medium |
| F6 | Strong cash conversion and net cash | FCF / sales 23.7%; net cash $33.8B | Positive |

### WACC × terminal-growth sensitivity (implied $ per share)

| WACC \ g | 2.0% | 2.5% | 3.0% |
|---:|---:|---:|---:|
| 7.0% | 160.47 | 175.14 | 193.47 |
| 7.5% | 145.95 | 157.73 | 172.13 |
| 8.0% | 133.85 | **143.49** | 155.05 |
| 8.5% | 123.61 | 131.62 | 141.08 |
| 9.0% | **114.84** | 121.58 | 129.44 |

## 5. Business impact

- **F1 and F2:** a reviewer should challenge the discount rate and terminal growth before anything
  else; small changes there outweigh most operating detail.
- **F3:** regional concentration is a diligence item, not a modelled risk.
- **F4 and F5:** per-share and cash figures are simplified; treat them as a screening view.

## 6. Recommendation

| Priority | Action |
|---|---|
| 1 | Agree a discount-rate and terminal-growth policy, and report the grid with every valuation |
| 2 | Replace the CFO − capex proxy with a full unlevered free-cash-flow build where filings allow |
| 3 | Model share count from the capital-return policy instead of freezing it |
| 4 | Keep the stance at Watch until the kill and upgrade triggers in the memo (§5) are tested |

## 7. Next action

Re-run on the next reported period with the same assumptions, compare against this baseline, and
review any change in stance. The monitoring rules emit `REVIEW` (Watch) for this snapshot; no
automated high-severity breach is triggered.

## How this maps to a client engagement

For a client, the same workflow runs on the client's chosen companies and data, with the client's
assumption policy, and the headline numbers are locked in tests so later edits cannot change them
silently. See [SERVICE.md](../SERVICE.md).
