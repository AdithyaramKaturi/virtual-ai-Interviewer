import streamlit as st

import dashboard
import landing
import auth

# Configure the page before any Streamlit screen is drawn.
st.set_page_config(page_title="AI Interviewer", layout="centered")

# Initialise account and demo session state.
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False
if "demo" not in st.session_state:
    st.session_state["demo"] = False
if "account" not in st.session_state:
    st.session_state["account"] = None

# Read the route from the landing and authentication links.
mode = st.query_params.get("mode", "landing")

# Render landing, login or account creation pages.
if mode == "demo":
    st.session_state["authenticated"] = False
    st.session_state["demo"] = True
    st.session_state["account"] = None
    st.session_state["step"] = "name"
    st.query_params["mode"] = "dashboard"
    st.rerun()
elif mode == "login":
    auth.show_login_page()
elif mode == "signup":
    auth.show_signup_page()
elif mode == "dashboard":
    if not st.session_state["authenticated"] and not st.session_state["demo"]:
        st.query_params["mode"] = "login"
        st.rerun()
    else:
        dashboard.run_dashboard()
else:
    landing.show_landing_page()
