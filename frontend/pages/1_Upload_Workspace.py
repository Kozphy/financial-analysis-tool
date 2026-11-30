"""Upload workspace page for Phase 1 statement ingestion."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from frontend.components.validation_panel import render_confidence, render_validation_issues
from frontend.services.api_client import APIClient
from frontend.state.session import get_selected_company_id, set_selected_company_id

st.title("Upload Workspace")
st.caption("Ingest financial statements, inspect confidence, and review low-quality extractions.")

client = APIClient()

try:
    companies = client.list_companies()
except Exception as exc:  # noqa: BLE001
    companies = []
    st.error(f"Backend unavailable: {exc}")

company_options = {f"{c['name']} (#{c['id']})": c["id"] for c in companies}
selected_label = st.selectbox(
    "Company workspace",
    options=["Create / detect from upload"] + list(company_options.keys()),
)
selected_company_id = None if selected_label == "Create / detect from upload" else company_options[selected_label]
if selected_company_id is not None:
    set_selected_company_id(selected_company_id)

with st.expander("Create company manually", expanded=not companies):
    with st.form("create_company_form"):
        name = st.text_input("Company name", value="Demo Company")
        ticker = st.text_input("Ticker (optional)")
        submitted = st.form_submit_button("Create company")
        if submitted:
            try:
                company = client.create_company(name=name, ticker=ticker or None)
                set_selected_company_id(company["id"])
                st.success(f"Created company #{company['id']}: {company['name']}")
                st.rerun()
            except Exception as exc:  # noqa: BLE001
                st.error(f"Could not create company via API: {exc}")

st.subheader("Upload statement")
company_name_hint = st.text_input(
    "Company name hint (used when no company is selected)",
    value="",
    help="If set, backend will create or attach the company automatically.",
)
uploaded = st.file_uploader(
    "PDF / CSV / Excel / JSON",
    type=["pdf", "csv", "xlsx", "xls", "json"],
)

if uploaded is not None and st.button("Parse and store upload", type="primary"):
    try:
        result = client.upload_statement(
            filename=uploaded.name,
            content=uploaded.getvalue(),
            content_type=uploaded.type,
            company_id=selected_company_id or get_selected_company_id(),
            company_name=company_name_hint or None,
        )
        st.session_state["last_upload_id"] = result["upload_id"]
        if result.get("company_id"):
            set_selected_company_id(result["company_id"])
        st.success(
            f"Upload #{result['upload_id']} stored with status `{result['status']}` "
            f"({len(result.get('statement_ids', []))} statement period(s))."
        )
    except Exception as exc:  # noqa: BLE001
        st.error(f"Upload failed: {exc}")

upload_id = st.session_state.get("last_upload_id")
if upload_id:
    st.subheader("Latest upload status")
    try:
        detail = client.get_upload(int(upload_id))
        render_confidence(detail.get("confidence"), bool(detail.get("needs_review")))
        st.write(
            {
                "upload_id": detail["upload_id"],
                "filename": detail["filename"],
                "status": detail["status"],
                "parser": detail.get("parser_name"),
                "company_id": detail.get("company_id"),
                "statement_ids": detail.get("statement_ids"),
            }
        )
        render_validation_issues(detail.get("issues") or [])
        extraction = detail.get("extraction") or {}
        periods = extraction.get("periods") or []
        if periods:
            st.subheader("Extracted periods")
            for period in periods:
                st.markdown(f"**{period.get('period')}**")
                fields = period.get("fields") or {}
                confidence = period.get("field_confidence") or {}
                rows = [
                    {
                        "field": key,
                        "value": value,
                        "confidence": confidence.get(key),
                    }
                    for key, value in fields.items()
                ]
                st.dataframe(pd.DataFrame(rows), use_container_width=True)
    except Exception as exc:  # noqa: BLE001
        st.error(f"Could not load upload detail: {exc}")

company_id = get_selected_company_id()
if company_id:
    st.subheader(f"Normalized statements for company #{company_id}")
    try:
        payload = client.list_statements(int(company_id))
        statements = payload.get("statements") or []
        st.caption(
            f"{payload.get('meta', {}).get('count', len(statements))} periods · "
            f"{payload.get('meta', {}).get('needs_review', 0)} need review"
        )
        for statement in statements:
            with st.expander(
                f"{statement['period']} · {statement['status']} · "
                f"confidence={statement.get('confidence')}",
                expanded=statement.get("status") == "needs_review",
            ):
                render_validation_issues(statement.get("issues") or [])
                edited = st.data_editor(
                    pd.DataFrame(
                        [
                            {
                                "field": key,
                                "value": value,
                                "confidence": (statement.get("field_confidence") or {}).get(key),
                            }
                            for key, value in (statement.get("fields") or {}).items()
                        ]
                    ),
                    use_container_width=True,
                    key=f"editor_{statement['id']}",
                )
                if st.button("Accept corrected fields", key=f"accept_{statement['id']}"):
                    fields = {
                        str(row["field"]): float(row["value"])
                        for _, row in edited.iterrows()
                        if row.get("field") is not None and row.get("value") is not None
                    }
                    updated = client.patch_statement(
                        company_id=int(company_id),
                        statement_id=int(statement["id"]),
                        fields=fields,
                        status="accepted",
                    )
                    st.success(f"Statement #{updated['id']} marked accepted.")
                    st.rerun()
    except Exception as exc:  # noqa: BLE001
        st.error(f"Could not load statements: {exc}")
