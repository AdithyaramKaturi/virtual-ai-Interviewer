import hashlib
import re
import sqlite3
import secrets
from pathlib import Path

import streamlit as st


# Store account data in a local SQLite database beside the application.
DATABASE_PATH = Path(__file__).resolve().parent / "accounts.db"


# Create the accounts table once when authentication is first used.
def create_accounts_table():
    connection = sqlite3.connect(DATABASE_PATH)
    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()
    finally:
        connection.close()


# Check whether an email address has a simple valid format.
def is_valid_email(email):
    return re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) is not None


# Create a salted password hash that is safe to store.
def hash_password(password, salt):
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        120000,
    )
    return digest.hex()


# Create an account and return a friendly success or failure message.
def create_account(name, email, password, confirm_password):
    name = " ".join(name.strip().split())
    email = email.strip().lower()

    if not name:
        return False, "Please enter your full name."
    if len(name) > 80:
        return False, "Please keep your name to 80 characters or fewer."
    if not is_valid_email(email):
        return False, "Please enter a valid email address."
    if len(password) < 8:
        return False, "Your password must be at least 8 characters."
    if password != confirm_password:
        return False, "The password and confirmation password do not match."

    try:
        create_accounts_table()
        salt = secrets.token_hex(16)
        password_hash = hash_password(password, salt)
        connection = sqlite3.connect(DATABASE_PATH)
        try:
            connection.execute(
                "INSERT INTO accounts (name, email, password_hash, salt) VALUES (?, ?, ?, ?)",
                (name, email, password_hash, salt),
            )
            connection.commit()
        finally:
            connection.close()
        return True, "Your account was created successfully."
    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."
    except Exception:
        return False, "Account creation failed. Please try again."


# Verify an email and password and return the account details.
def login_account(email, password):
    email = email.strip().lower()
    if not is_valid_email(email):
        return None, "Please enter a valid email address."
    if not password:
        return None, "Please enter your password."

    try:
        create_accounts_table()
        connection = sqlite3.connect(DATABASE_PATH)
        try:
            row = connection.execute(
                "SELECT id, name, email, password_hash, salt FROM accounts WHERE email = ?",
                (email,),
            ).fetchone()
        finally:
            connection.close()
    except Exception:
        return None, "Login is unavailable right now. Please try again."

    if row is None:
        return None, "The email or password is incorrect."

    account_id, name, account_email, stored_hash, salt = row
    supplied_hash = hash_password(password, salt)
    if not secrets.compare_digest(stored_hash, supplied_hash):
        return None, "The email or password is incorrect."

    return {
        "id": account_id,
        "name": name,
        "email": account_email,
    }, None


# Apply professional authentication-page styling.
def auth_css():
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html {scroll-behavior:smooth;}
body {overflow-x:hidden;}
.stApp {background:#F8FAFC!important;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#111827;}
[data-testid="stHeader"] {height:72px!important;background:#FFFFFF!important;border-bottom:1px solid #E2E8F0!important;
  box-shadow:0 1px 8px rgba(15,23,42,.04)!important;}
[data-testid="stToolbar"],[data-testid="stDecoration"] {display:none!important;}
.block-container {max-width:1180px!important;padding-top:72px!important;}
.auth-shell {min-height:calc(100vh - 72px);display:grid;grid-template-columns:minmax(0,1.08fr) minmax(380px,.92fr);
  background:#FFFFFF;border-left:1px solid #E2E8F0;border-right:1px solid #E2E8F0;}
.auth-brand {position:relative;overflow:hidden;padding:64px;background:linear-gradient(145deg,#EFF6FF,#FFFFFF);
  border-right:1px solid #E2E8F0;display:flex;flex-direction:column;justify-content:center;}
.auth-brand-logo {position:absolute;top:34px;left:64px;display:flex;align-items:center;gap:10px;color:#0F172A;
  font-size:18px;font-weight:800;text-decoration:none!important;}
.auth-signup-brand {min-height:calc(100vh - 180px);position:relative;padding:26px 0 0;background:#F3F8FF;}
.auth-signup-brand-logo {display:flex;align-items:center;gap:10px;color:#0F172A!important;font-size:17px;
  font-weight:800;text-decoration:none!important;margin:0 0 20px;}
.auth-signup-copy {min-height:390px;padding:48px 34px;border:1px solid #D9E7F7;border-radius:20px;
  background:linear-gradient(145deg,#EEF6FF,#FFFFFF 76%);}
.auth-signup-copy h2 {margin:0 0 16px;color:#111827;font-size:27px;line-height:1.2;letter-spacing:-.025em;}
.auth-signup-copy p {margin:0 0 22px;color:#475569;font-size:14px;line-height:1.7;}
.auth-signup-copy ul {margin:0;padding-left:22px;color:#475569;font-size:14px;line-height:2;}
.auth-form-heading {margin:10px 0 22px;}
.auth-form-heading h1 {display:inline-block;margin:0 0 9px;padding-bottom:7px;
  color:#111827;font-size:38px;line-height:1.1;letter-spacing:-.035em;}
.auth-form-heading p {margin:0;color:#64748B;font-size:14px;line-height:1.6;}
.auth-form-card {padding:24px 24px 20px;border:1px solid #E2E8F0;border-radius:18px;background:#FFFFFF;
  box-shadow:0 16px 38px rgba(15,23,42,.06);}
.auth-form-card [data-testid="stForm"] {padding:0!important;border:0!important;background:transparent!important;}
.stApp [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stFormSubmitButton"] button {
  color:#111827!important;background:#FFFFFF!important;border:1px solid #CBD5E1!important;box-shadow:none!important;
}
.stApp [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stFormSubmitButton"] button * {color:#111827!important;}
.stApp [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stFormSubmitButton"] button:hover {
  background:#F8FAFC!important;border-color:#94A3B8!important;
}
.stApp [data-testid="stVerticalBlockBorderWrapper"] {
  border:1px solid #E2E8F0!important;border-radius:18px!important;background:#FFFFFF!important;
  box-shadow:0 16px 38px rgba(15,23,42,.06)!important;
}
.auth-demo-link {display:flex;min-height:46px;align-items:center;justify-content:center;margin-top:12px;
  border:1px solid #E2E8F0;border-radius:9px;background:#FFFFFF;color:#1E293B!important;
  font-size:14px;font-weight:700;text-decoration:none!important;transition:.18s ease;}
.auth-demo-link:hover {background:#F8FAFC;border-color:#94A3B8;}
.auth-page-links {display:flex;flex-direction:column;gap:10px;margin-top:12px;}
.auth-page-links [data-testid="stButton"] button {color:#1E293B!important;background:#FFFFFF!important;
  border-color:#E2E8F0!important;box-shadow:none!important;}
.auth-page-links [data-testid="stButton"] button * {color:#1E293B!important;}
.auth-brand-mark {width:38px;height:38px;border-radius:10px;background:#2563EB;color:white;
  display:grid;place-items:center;font-size:18px;}
.auth-preview {max-width:520px;margin:auto;padding:20px;border:1px solid #DBEAFE;border-radius:16px;background:white;
  box-shadow:0 24px 60px rgba(15,23,42,.10);}
.auth-preview-top {height:44px;border-bottom:1px solid #E2E8F0;display:flex;align-items:center;gap:7px;
  color:#2563EB;font-size:11px;font-weight:800;}
.auth-dot {width:8px;height:8px;border-radius:50%;background:#CBD5E1;}
.auth-preview-top span:last-child {margin-left:auto;}
.auth-video-grid {display:grid;grid-template-columns:1fr 1fr;gap:9px;padding:12px;}
.auth-video {height:180px;border-radius:9px;position:relative;overflow:hidden;}
.auth-video.ai {background:linear-gradient(145deg,#172554,#334155);}
.auth-video.candidate {background:linear-gradient(145deg,#CBD5E1,#E2E8F0);}
.auth-video.ai:before {content:"";position:absolute;width:58px;height:58px;border-radius:50%;background:#BFDBFE;
  left:calc(50% - 29px);top:35px;border:5px solid #93C5FD;}
.auth-video.candidate:before {content:"";position:absolute;width:58px;height:58px;border-radius:50%;background:white;
  left:calc(50% - 29px);top:35px;}
.auth-video:after {content:"";position:absolute;width:150px;height:110px;border-radius:80px 80px 0 0;
  left:calc(50% - 75px);bottom:-55px;background:#64748B;}
.auth-video.ai:after {background:#475569;}
.auth-preview-label {position:absolute;left:8px;bottom:8px;padding:5px 7px;border-radius:5px;background:#2563EB;
  color:white;font-size:9px;font-weight:800;}
.auth-preview-question {margin:0 12px 12px;padding:12px;border:1px solid #DBEAFE;border-radius:9px;
  color:#334155;font-size:12px;font-weight:700;}
.auth-form-panel {display:flex;align-items:center;justify-content:center;padding:48px;}
.auth-form {width:min(420px,100%);}
.auth-form h1 {margin:0 0 8px;font-size:38px;line-height:1.1;letter-spacing:-.035em;color:#0F172A;}
.auth-form-subtitle {margin:0 0 28px;color:#64748B;font-size:15px;line-height:1.6;}
.stApp [data-testid="stTextInput"] label,
.stApp [data-testid="stTextInput"] label p {
  color:#334155!important;font-weight:600!important;text-decoration:none!important;
}
.stApp [data-testid="stTextInput"] input,
.stApp [data-baseweb="input"] input {
  height:48px!important;border-radius:9px!important;border:1px solid #CBD5E1!important;
  background:#FFFFFF!important;background-color:#FFFFFF!important;color:#0F172A!important;
  color-scheme:light;-webkit-text-fill-color:#0F172A!important;
  caret-color:#2563EB!important;box-shadow:none!important;
}
.stApp [data-testid="stTextInput"] input:-webkit-autofill,
.stApp [data-testid="stTextInput"] input:-webkit-autofill:hover,
.stApp [data-testid="stTextInput"] input:-webkit-autofill:focus,
.stApp [data-baseweb="input"] input:-webkit-autofill,
.stApp [data-baseweb="input"] input:-webkit-autofill:hover,
.stApp [data-baseweb="input"] input:-webkit-autofill:focus {
  -webkit-text-fill-color:#0F172A!important;
  -webkit-box-shadow:0 0 0 1000px #FFFFFF inset!important;
  box-shadow:0 0 0 1000px #FFFFFF inset!important;
  background-color:#FFFFFF!important;
  caret-color:#2563EB!important;
}
.stApp [data-testid="stTextInput"] [data-baseweb="input"],
.stApp [data-testid="stTextInput"] [data-baseweb="base-input"],
.stApp [data-testid="stTextInput"] [data-baseweb="input"] > div,
.stApp [data-testid="stTextInput"] [data-baseweb="base-input"] > div {
  background:#FFFFFF!important;background-color:#FFFFFF!important;
}
.stApp [data-testid="stTextInput"] button,
.stApp [data-testid="stTextInput"] [role="button"],
.stApp [data-baseweb="input"] button,
.stApp [data-baseweb="base-input"] button {
  background:#FFFFFF!important;background-color:#FFFFFF!important;color:#334155!important;
  border:0!important;border-left:1px solid #E2E8F0!important;box-shadow:none!important;
}
.stApp [data-testid="stTextInput"] button *,
.stApp [data-testid="stTextInput"] [role="button"] *,
.stApp [data-baseweb="input"] button *,
.stApp [data-baseweb="base-input"] button * {
  background:transparent!important;color:#334155!important;fill:#334155!important;
}
.stApp [data-testid="InputInstructions"] {display:none!important;}
.stApp [data-testid="stTextInput"] input::placeholder,
.stApp [data-baseweb="input"] input::placeholder {
  color:#94A3B8!important;-webkit-text-fill-color:#94A3B8!important;opacity:1!important;
}
.stApp [data-testid="stTextInput"] input:focus,
.stApp [data-baseweb="input"] input:focus {
  border-color:#2563EB!important;box-shadow:0 0 0 3px #DBEAFE!important;
}
.stApp [data-testid="stFormSubmitButton"] button,
.stApp [data-testid="stButton"] button {
  width:100%!important;
  min-height:46px!important;border-radius:9px!important;border:1px solid #2563EB!important;
  background:#2563EB!important;color:#FFFFFF!important;font-weight:700!important;
  box-shadow:0 8px 20px rgba(37,99,235,.14)!important;cursor:pointer!important;
}
.stApp [data-testid="stFormSubmitButton"] button *,
.stApp [data-testid="stButton"] button * {color:#FFFFFF!important;fill:#FFFFFF!important;}
.stApp [data-testid="stButton"] button[kind="secondary"] {
  background:#FFFFFF!important;color:#1E293B!important;border-color:#CBD5E1!important;box-shadow:none!important;
}
.stApp [data-testid="stButton"] button[kind="secondary"] * {color:#1E293B!important;fill:#1E293B!important;}
.stApp [data-testid="stForm"] {padding:0!important;border:0!important;background:transparent!important;}
.stApp [data-testid="stMarkdownContainer"] p {color:#64748B;}
.auth-links {margin-top:18px;text-align:center;color:#64748B;font-size:13px;}
.auth-links a {color:#2563EB;font-weight:700;text-decoration:none;}
.auth-divider {display:flex;align-items:center;gap:12px;margin:18px 0;color:#94A3B8;font-size:12px;}
.auth-divider:before,.auth-divider:after {content:"";height:1px;background:#E2E8F0;flex:1;}
@media (max-width:900px) {
  .auth-shell {grid-template-columns:1fr;}
  .auth-brand {display:none;}
  .auth-signup-brand {display:none;}
  .auth-form-panel {min-height:calc(100vh - 72px);padding:36px 24px;}
}
@media (max-width:620px) {
  .auth-form-heading h1 {font-size:32px;}
  .auth-form-card {padding:18px 16px;}
}
</style>
"""


# Render a reusable brand card beside the authentication forms.
def auth_brand_card():
    return """
<div class="auth-brand">
  <a class="auth-brand-logo" href="?mode=landing"><span class="auth-brand-mark">AI</span>AI Interviewer</a>
  <div class="auth-preview">
    <div class="auth-preview-top"><span class="auth-dot"></span><span class="auth-dot"></span>
      <span>AI Interview Session</span><span>04:32</span></div>
    <div class="auth-video-grid">
      <div class="auth-video ai"><span class="auth-preview-label">AI Interviewer</span></div>
      <div class="auth-video candidate"><span class="auth-preview-label">Candidate</span></div>
    </div>
    <div class="auth-preview-question">Tell me about a challenging project you've worked on.</div>
  </div>
</div>
"""


# Render the signup benefit panel matching the account creation design.
def auth_signup_brand():
    return """
<div class="auth-signup-brand">
  <a class="auth-signup-brand-logo" href="?mode=landing">
    <span class="auth-brand-mark">AI</span>AI Interviewer
  </a>
  <div class="auth-signup-copy">
    <h2>Create a stronger first impression.</h2>
    <p>Create your free account to begin personalized interview practice.</p>
    <ul>
      <li>Practice with personalized interview questions</li>
      <li>Choose video or text interview mode</li>
      <li>Get focused feedback and a clear next step</li>
    </ul>
  </div>
</div>
"""


# Show the account sign-in page and verify credentials.
def show_login_page():
    st.markdown(auth_css(), unsafe_allow_html=True)
    columns = st.columns([1.08, 0.92], gap="large")

    with columns[0]:
        st.markdown(auth_brand_card(), unsafe_allow_html=True)

    with columns[1]:
        st.markdown(
            '<div class="auth-form"><h1>Welcome back</h1>'
            '<p class="auth-form-subtitle">Sign in to continue your interview preparation.</p></div>',
            unsafe_allow_html=True,
        )
        with st.form("login_form", clear_on_submit=False):
            email = st.text_input("Email address", placeholder="you@example.com")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submitted = st.form_submit_button("Sign in")

        if submitted:
            account, error = login_account(email, password)
            if error:
                st.error(error)
            else:
                st.session_state["authenticated"] = True
                st.session_state["demo"] = False
                st.session_state["account"] = account
                st.session_state["step"] = "name"
                st.query_params["mode"] = "dashboard"
                st.rerun()

        st.markdown('<div class="auth-divider">or</div>', unsafe_allow_html=True)
        if st.button("Try Demo — No account needed"):
            st.session_state["authenticated"] = False
            st.session_state["demo"] = True
            st.session_state["account"] = None
            st.session_state["step"] = "name"
            st.query_params["mode"] = "dashboard"
            st.rerun()
        st.markdown(
            '<div class="auth-links">New to AI Interviewer? '
            '<a href="?mode=signup">Create an account</a><br>'
            '<a href="?mode=landing">Back to the website</a></div>',
            unsafe_allow_html=True,
        )


# Show the account creation page and create a new local account.
def show_signup_page():
    st.markdown(auth_css(), unsafe_allow_html=True)
    columns = st.columns([1, 1], gap="large")

    with columns[0]:
        st.markdown(auth_signup_brand(), unsafe_allow_html=True)

    with columns[1]:
        st.markdown(
            '<div class="auth-form-heading"><h1>Create your account</h1>'
            '<p>It only takes a moment to get started.</p></div>',
            unsafe_allow_html=True,
        )
        with st.container(border=True):
            with st.form("signup_form", clear_on_submit=False):
                name = st.text_input("Full name", placeholder="Your name")
                email = st.text_input("Email address", placeholder="you@example.com")
                password = st.text_input("Password (8+ characters)", type="password", placeholder="At least 8 characters")
                confirm_password = st.text_input(
                    "Confirm password",
                    type="password",
                    placeholder="Re-enter your password",
                )
                submitted = st.form_submit_button("Create account")

        if submitted:
            created, message = create_account(
                name,
                email,
                password,
                confirm_password,
            )
            if not created:
                st.error(message)
            else:
                st.success(message)
                st.session_state["authenticated"] = False
                st.session_state["demo"] = False
                st.session_state["account"] = None
                st.session_state["step"] = "name"
                st.query_params["mode"] = "login"
                st.rerun()

        st.markdown('<div class="auth-divider">or</div>', unsafe_allow_html=True)
        st.markdown(
            '<a class="auth-demo-link" href="?mode=demo">Try Demo</a>'
            '<div class="auth-links">Already have an account? '
            '<a href="?mode=login">Log in</a><br>'
            '<a href="?mode=landing">Back to home</a></div>',
            unsafe_allow_html=True,
        )
