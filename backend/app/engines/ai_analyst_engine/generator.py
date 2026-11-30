"""AI analyst report drafting with deterministic fallbacks."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AnalystContext:
    company_name: str
    ratios: dict[str, float | None]
    risks: list[str]
    valuation_summary: str | None = None


class AIAnalystEngine:
    """Draft investment-style narratives grounded in structured inputs.

    The skeleton uses a deterministic template so the platform remains usable
    without an API key. Wire OpenAI later behind the same interface.
    """

    def generate_markdown(self, context: AnalystContext) -> str:
        risk_lines = "\n".join(f"- {item}" for item in context.risks) or (
            "- No material rule-based risks detected."
        )
        ratio_lines = "\n".join(
            f"- {name}: {value if value is not None else 'n/a'}"
            for name, value in context.ratios.items()
        )
        valuation = context.valuation_summary or "Valuation not requested for this draft."
        lines = [
            f"# {context.company_name} — AI Analyst Draft",
            "",
            "## Performance Snapshot",
            ratio_lines,
            "",
            "## Risk Signals",
            risk_lines,
            "",
            "## Valuation",
            valuation,
            "",
            "## Caveats",
            "- This draft is generated from structured platform outputs.",
            "- Deterministic calculations take precedence over narrative interpretation.",
            "- Not investment advice.",
            "",
        ]
        return "\n".join(lines)
