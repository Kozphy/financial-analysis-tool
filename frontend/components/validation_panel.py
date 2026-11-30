"""Validation issue and confidence display helpers."""

from __future__ import annotations

import pandas as pd
import streamlit as st


def render_validation_issues(issues: list[dict]) -> None:
    if not issues:
        st.success("No validation issues flagged.")
        return
    st.warning(f"{len(issues)} validation issue(s) require attention.")
    st.dataframe(pd.DataFrame(issues), use_container_width=True)


def render_confidence(confidence: float | None, needs_review: bool) -> None:
    if confidence is None:
        st.metric("Extraction confidence", "n/a")
        return
    st.metric("Extraction confidence", f"{confidence:.0%}")
    if needs_review:
        st.info("Low-confidence or incomplete fields were detected. Review before analysis.")
