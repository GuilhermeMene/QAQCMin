"""
API client file to handle the authentication request and headers
"""

import os
import requests
import streamlit as st

API_BASE_URL = os.environ.get("API_BASE_URL", "http://backend:8000")


def auth_headers(token: str | None = None) -> dict[str, str]:
    tok = token or st.session_state.get("token")
    return {"Authorization": f"Bearer {tok}"} if tok else {}


def fetch_me(token: str) -> dict | None:
    """
    Fetch the authentication token from the response
    """
    
    try:
        res = requests.get(
            f"{API_BASE_URL}/auth/me",
            headers=auth_headers(token),
            timeout=5,
        )
    except requests.RequestException:
        return None

    if res.status_code == 200:
        return res.json()
    return None


def api_request(method: str, path: str, **kwargs) -> requests.Response:
    headers = {**auth_headers(), **kwargs.pop("headers", {})}
    timeout = kwargs.pop("timeout", 10)
    res = requests.request(
        method,
        f"{API_BASE_URL}{path}",
        headers=headers,
        timeout=timeout,
        **kwargs,
    )
    if res.status_code == 401:
        for key in ("token", "user"):
            st.session_state.pop(key, None)
        st.rerun()
    return res