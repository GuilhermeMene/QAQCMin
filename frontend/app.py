"""
App file - authentication and
"""

import streamlit as st
from api_client import fetch_me
from views import blanks, duplicates, login, overview, reports, standards, standards_crm, new_batch

#Page setup 
st.set_page_config(page_title="QAQCMin", page_icon=":pick:")
st.logo(image="assets/banner.png", size=70, icon_image="assets/icon.png", icon_size=70)
st.set_page_config(page_title="QAQCMin", layout="wide")

#Remove Deploy button for while
st.markdown(
    r"""
    <style>
    .stAppDeployButton {
            visibility: hidden;
        }
    </style>
    """, unsafe_allow_html=True
)

def is_authenticated() -> bool:
    """
    Function verify authentication state
    """

    token = st.session_state.get("token")
    if not token:
        return False
    if "user" not in st.session_state:
        user = fetch_me(token)
        if not user:
            st.session_state.pop("token", None)
            return False
        st.session_state["user"] = user
    return True

#Call login page if not authenticated
if not is_authenticated():
    pages = [st.Page(login.render, title="Sign In", icon=":material/login:")]
    st.navigation(pages).run()
    st.stop()
else:
    #Set the pages of the QAQCMin 'viewer'
    pages = [
        st.Page(overview.render, title="Overview", icon=":material/dashboard:", url_path="overview", default=True),
        st.Page(duplicates.render, title="Duplicate samples", icon=":material/scatter_plot:", url_path="duplicates"),
        st.Page(standards.render, title="Standard samples", icon=":material/show_chart:", url_path="standards"),
        st.Page(blanks.render, title="Blank samples", icon=":material/science:", url_path="blanks"),
        st.Page(reports.render, title="Reports", icon=":material/description:", url_path="reports"),
    ]
    #Get the user role for additional permission
    # #Get the user role to check permissions
    role = st.session_state["user"].get("role", "viewer")
    if role == 'geologist':
        pages.append(st.Page(standards_crm.render, title="Standards (CRM)", icon=":material/show_chart:", url_path="standards_crm")           
        )
        pages.append(st.Page(new_batch.render, title="New batch", icon=":material/upload_file:", url_path="new_batch")             
        )

with st.sidebar:
    st.caption(f"User: {st.session_state['user']['username']} ({st.session_state["user"].get("role", "viewer")})")
    if st.button("Logout", use_container_width=True):
        for k in ("token", "user"):
            st.session_state.pop(k, None)
        st.rerun()

pg = st.navigation(pages)
pg.run()
