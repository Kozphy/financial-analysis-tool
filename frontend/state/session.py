"""Simple Streamlit session helpers."""

from __future__ import annotations

import streamlit as st


def get_selected_company_id() -> int | None:
    return st.session_state.get("selected_company_id")


def set_selected_company_id(company_id: int | None) -> None:
    st.session_state["selected_company_id"] = company_id


def get_latest_ratios() -> dict[str, float | None]:
    return st.session_state.get("latest_ratios", {})


def set_latest_ratios(ratios: dict[str, float | None]) -> None:
    st.session_state["latest_ratios"] = ratios
