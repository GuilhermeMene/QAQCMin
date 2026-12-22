"""
Login page of the frontend 
"""

import os
import requests
import streamlit as st

API_BASE_URL = os.environ.get("API_BASE_URL", "http://backend:8000")


def render():
    """
    Main render of login page 
    login tab: for users already in database 
    register tab: create new user
    """
    
    st.title("QAQCMin — Sign In")
    tab_login, tab_register = st.tabs(["Login", "Create Account"])

    with tab_login:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign In")

        if submitted:
            res = requests.post(
                f"{API_BASE_URL}/auth/login",
                json={"username": username, "password": password},
                timeout=10,
            )
            if res.status_code == 200:
                data = res.json()
                st.session_state["token"] = data["access_token"]
                st.session_state["user"] = data["user"]
                st.rerun()
            else:
                st.error(res.json().get("detail", "Login failed"))

    with tab_register:
        with st.form("register_form"):
            new_username = st.text_input("Username", key="reg_user")
            new_email = st.text_input("Email", key="reg_email")
            new_password = st.text_input(
                "Password (min 8 chars)", type="password", key="reg_pass"
            )
            role = st.selectbox("Role", ["geologist", "viewer"])
            created = st.form_submit_button("Create User")

        if created:
            res = requests.post(
                f"{API_BASE_URL}/auth/register",
                json={
                    "username": new_username,
                    "email": new_email,
                    "password": new_password,
                    "role": role,
                },
                timeout=10,
            )
            if res.status_code == 201:
                st.success("User created. Switch to the Login tab to sign in.")
            elif res.status_code == 422:
                st.error("Please check the email address and other fields.")
            else:
                st.error(res.json().get("detail", "Registration failed"))