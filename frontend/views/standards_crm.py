"""
Standards CRM page
"""

import os
import requests
import streamlit as st
import pandas as pd

API_BASE_URL = os.environ.get("API_BASE_URL", "http://backend:8000")
COLUMNS = ["standard_name", "analyte", "unit", "mean", "stdev"]

def render():
    st.header("Standards CRM ")
    headers = {"Authorization": f"Bearer {st.session_state.get('token', '')}"}

    res = requests.get(f"{API_BASE_URL}/standards", headers=headers, timeout=10)
    if not res.ok:
        st.error(f"Could not load standards ({res.status_code}). Please sign in again.")
        return

    edited = st.data_editor(
        pd.DataFrame(res.json(), columns=COLUMNS).astype({"mean": float, "stdev": float}),
        num_rows="dynamic",
        hide_index=True,
        column_config={
            "standard_name": st.column_config.TextColumn("Standard", required=True),
            "analyte": st.column_config.TextColumn("Analyte", required=True),
            "unit": st.column_config.SelectboxColumn("Unit", options=["ppm", "pct"], required=True),
            "mean": st.column_config.NumberColumn("Mean", required=True, format="%.4f"),
            "stdev": st.column_config.NumberColumn("Std dev", required=True, min_value=0.0, format="%.4f"),
        },
        key="std_editor"
    )

    if st.button("Save changes", type="primary"):
        changes = st.session_state["std_editor"]
        
        if edited.empty:
            st.error("You can't delete every standard.")
            return
        res = requests.put(f"{API_BASE_URL}/standards", headers=headers,
                           json=edited.to_dict("records"), timeout=10)
        if (len(changes.added_rows) > 0 and res.ok) or (len(changes.deleted_rows) > 0 and res.ok):
            st.success("Standards saved.")
        else:
            if res.status_code == 200 and len(changes.added_rows) == 0:
                st.error("Fill in every cell before saving.")
            else:
                st.error(f"Could not save ({res.status_code}): {res.text}")
                
