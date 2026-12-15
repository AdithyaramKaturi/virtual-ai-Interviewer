import os

import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader


# Load the optional local key file once when this module is imported.
load_dotenv()


# Find a required API key in environment variables or Streamlit secrets.
def get_key(name):
    value = os.getenv(name)
    if value:
        return value
    try:
        value = st.secrets[name]
    except Exception:
        value = None
    if not value:
        raise Exception(
            f"A required API key is missing. Open your .env file, add {name}, and restart the app."
        )
    return value


# Read uploaded PDF text in memory and reject scanned or damaged PDFs.
def read_resume(uploaded_file):
    file_name = getattr(uploaded_file, "name", "")
    if not file_name.lower().endswith(".pdf"):
        raise Exception(
            "That file is not a PDF. Please upload your resume as a .pdf file."
        )
    try:
        reader = PdfReader(uploaded_file)
        if reader.is_encrypted:
            raise Exception("encrypted")
        pages = []
        for page in reader.pages:
            pages.append(page.extract_text() or "")
        text = "\n\n".join(pages).strip()
    except Exception:
        raise Exception(
            "I couldn't open this PDF. It may be damaged or password-protected. "
            "Please try another file."
        )
    if len(text) < 100:
        raise Exception(
            "I couldn't find any text in this PDF. It may be a scanned picture. "
            "Please upload a PDF where you can select and copy the text."
        )
    return text[:6000]


# Remove line breaks, collapse spaces and limit text before AI use.
def clean_one_line(text, max_length):
    cleaned = " ".join(str(text).split())
    return cleaned[:max_length].strip()
