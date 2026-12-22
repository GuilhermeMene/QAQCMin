"""
Frontend file of the QAQCMin - setup of frontend using streamlit
"""

import os
import requests
import streamlit as st

API_BASE_URL = os.environ["API_BASE_URL"]

st.title("QAQCMin - QAQC for exploration geochemistry")
if st.button("Check Backend & DB"):
    res = requests.get(f"{API_BASE_URL}/health", timeout=5)
    st.json(res.json())
