"""Field-label and numeric normalization helpers."""

from __future__ import annotations

import re
from typing import Any

from backend.app.engines.upload_engine.schema import FIELD_ALIASES


def normalize_label(label: str) -> str:
    """Normalize a human/CSV header into a lookup key."""
    text = label.strip().lower()
    text = text.replace("%", " pct ")
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", "_", text).strip("_")
    return text


def canonical_field_name(label: str) -> str | None:
    """Map a raw label to a canonical schema field, if known."""
    key = normalize_label(label)
    return FIELD_ALIASES.get(key)


def parse_number(value: Any) -> float | None:
    """Parse common financial number formats into float."""
    if value is None:
        return None
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)

    text = str(value).strip()
    if not text or text.lower() in {"n/a", "na", "null", "-", "--"}:
        return None

    negative = False
    if text.startswith("(") and text.endswith(")"):
        negative = True
        text = text[1:-1]

    text = text.replace(",", "").replace("$", "").replace("£", "").replace("€", "")
    text = text.replace(" ", "")
    if text.endswith("%"):
        text = text[:-1]

    try:
        number = float(text)
    except ValueError:
        return None
    return -number if negative else number
