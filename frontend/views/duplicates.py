"""
Duplicate samples page
"""

import os
import requests
import streamlit as st

API_BASE_URL = os.environ.get("API_BASE_URL", "http://backend:8000")


def render():
    st.header("QAQCMin")
    st.subheader("Duplicate samples page")