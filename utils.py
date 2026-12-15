import os
import re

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


# Pull out just the person's name from natural replies like "hello my name is ram".
def extract_name(text):
    cleaned = clean_one_line(text, 120)
    if not cleaned:
        return ""

    # Remove common opening greetings like "hi", "hello", "hey there".
    greeting = r"^(?:(?:hi+|hello+|hey+|good\s+(?:morning|afternoon|evening)|namaste)(?:\s+(?:there|aria|priya|everyone|all))?[\s,!.:;-]+)+"
    cleaned = re.sub(greeting, "", cleaned, flags=re.IGNORECASE).strip()

    # Check if the whole message was just a greeting with no name.
    if re.fullmatch(r"(?:hi+|hello+|hey+|namaste|good\s+(?:morning|afternoon|evening))[\s!.,]*", cleaned, flags=re.IGNORECASE):
        return ""

    # Remove common self-introduction phrases before the actual name.
    intro_patterns = [
        r"^(?:well\s+|actually\s+)?(?:my\s+full\s+name\s+is|my\s+name\s+is|my\s+name's|name\s+is|name\s*[:=-])\s+",
        r"^(?:you\s+can\s+call\s+me|people\s+call\s+me|call\s+me)\s+",
        r"^(?:i\s+am|i'm|im|this\s+is|myself|my\s+self|it's|its)\s+",
    ]
    for _ in range(2):
        before = cleaned
        for pattern in intro_patterns:
            cleaned = re.sub(pattern, "", cleaned, flags=re.IGNORECASE).strip()
        if cleaned == before:
            break

    # Remove common trailing conversational clauses after the name.
    cleaned = re.split(
        r"(?:\s*[.,;!?]\s+|\s+(?:and\s+i(?:'m|\s+am)?|from\s+|here\b|nice\s+to\s+meet\b))",
        cleaned,
        maxsplit=1,
        flags=re.IGNORECASE,
    )[0]

    # Trim stray punctuation at the start or end.
    cleaned = cleaned.strip(" .,!?;:\"'()-")
    if not cleaned:
        return ""

    # Capitalize cleanly if the user typed in all lowercase or all uppercase.
    if cleaned.islower() or cleaned.isupper():
        cleaned = " ".join(word.capitalize() for word in cleaned.split())

    return clean_one_line(cleaned, 40)


# Pull out just the target role from natural replies like "I am applying for AI Engineer".
def extract_role(text):
    cleaned = clean_one_line(text, 120)
    if not cleaned:
        return ""

    # Remove common lead-in phrases before the role name.
    lead_patterns = [
        r"^(?:hi+|hello+|hey+)[\s,!.:;-]+",
        r"^(?:i\s+am|i'm|im)\s+(?:applying|looking|preparing|interviewing)\s+for\s+(?:the\s+|an?\s+)?",
        r"^(?:applying|looking|preparing|interviewing)\s+for\s+(?:the\s+|an?\s+)?",
        r"^(?:i\s+want(?:\s+to\s+apply)?\s+for|my\s+(?:target\s+)?role\s+is|role\s+is|role\s*[:=-]|for)\s+(?:the\s+|an?\s+)?",
    ]
    for _ in range(2):
        before = cleaned
        for pattern in lead_patterns:
            cleaned = re.sub(pattern, "", cleaned, flags=re.IGNORECASE).strip()
        if cleaned == before:
            break

    # Remove trailing words like "role", "position", or "job".
    cleaned = re.sub(r"\s+(?:role|position|job|profile)[\s.!?,]*$", "", cleaned, flags=re.IGNORECASE)
    cleaned = cleaned.strip(" .,!?;:\"'()-")
    return clean_one_line(cleaned, 60)
