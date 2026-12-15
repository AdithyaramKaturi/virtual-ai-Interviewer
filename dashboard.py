import streamlit as st

import html
import time

import ai_helpers
import avatar
import utils


# Configure the page before any Streamlit screen is drawn.
st.set_page_config(page_title="AI Interviewer", layout="centered")


# Clear all session values and return to the welcome screen.
def reset_session():
    for key in list(st.session_state.keys()):
        if key in ("authenticated", "demo", "account"):
            continue
        del st.session_state[key]
    st.session_state["step"] = "name"



# Initialise the session only once when the browser tab starts.
def initialise_session():
    if "step" not in st.session_state:
        st.session_state["step"] = "name"
    if "chat" not in st.session_state:
        st.session_state["chat"] = []
    if "minutes_left" not in st.session_state:
        st.session_state["minutes_left"] = None
    if "minutes_checked" not in st.session_state:
        st.session_state["minutes_checked"] = False
    if "aria_typing_seen" not in st.session_state:
        st.session_state["aria_typing_seen"] = []


# Apply the polished blue-and-white card layout and smooth interactive styling.
def dashboard_css():
    chat_steps = ("name", "role", "resume", "choose")
    current_step = st.session_state.get("step")
    is_chat_step = current_step in chat_steps
    card_width = "560px" if is_chat_step else "980px"
    if is_chat_step:
        view_align = "center"
        view_overflow = "hidden"
        card_height = "min(760px, calc(100dvh - 44px))"
        card_min_height = "min(560px, calc(100dvh - 44px))"
        card_max_height = "calc(100dvh - 44px)"
        card_overflow_y = "auto"
    else:
        view_align = "flex-start"
        view_overflow = "auto"
        card_height = "auto"
        card_min_height = "calc(100dvh - 44px)"
        card_max_height = "none"
        card_overflow_y = "visible"
    st.markdown(
        """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
  --ai-blue: #2563EB;
  --ai-blue-hover: #1D4ED8;
  --ai-blue-soft: #EFF6FF;
  --ai-border: #E2E8F0;
  --ai-text: #0F172A;
  --ai-muted: #64748B;
  --ai-ease: cubic-bezier(0.22, 1, 0.36, 1);
}

html, body {
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

.stApp {
  background: radial-gradient(circle at 20% 0%, #F5F8FF 0%, #EDF3FC 48%, #E6EEF9 100%) !important;
  color: #111827 !important;
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
}

[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"] {
  display: none !important;
}

/* Center the unified card cleanly on the soft blue canvas */
[data-testid="stAppViewContainer"] {
  background: transparent !important;
  min-height: 100dvh !important;
  height: 100dvh !important;
  padding: 0 !important;
  margin: 0 !important;
  box-sizing: border-box !important;
  overflow: hidden !important;
}

[data-testid="stAppViewContainer"] > div:has(.stMain) {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: __VIEW_ALIGN__ !important;
  width: 100% !important;
  min-height: 100dvh !important;
  height: 100dvh !important;
  padding: 22px 16px !important;
  box-sizing: border-box !important;
  overflow-x: hidden !important;
  overflow-y: __VIEW_OVERFLOW__ !important;
}

/* Single unified card wrapping BOTH the chat body and the bottom typing bar
   Matches both data-testid="stMain" AND data-testid="stAppScrollToBottomContainer" (used when st.chat_input is present) */
section.stMain,
[data-testid="stMain"],
[data-testid="stAppScrollToBottomContainer"] {
  box-sizing: border-box !important;
  position: relative !important;
  top: auto !important;
  left: auto !important;
  right: auto !important;
  bottom: auto !important;
  width: min(__CARD_WIDTH__, calc(100vw - 32px)) !important;
  max-width: __CARD_WIDTH__ !important;
  height: __CARD_HEIGHT__ !important;
  min-height: __CARD_MIN_HEIGHT__ !important;
  max-height: __CARD_MAX_HEIGHT__ !important;
  margin: 0 auto !important;
  padding: 0 !important;
  background: #FFFFFF !important;
  border: 1px solid rgba(217, 226, 240, 0.92) !important;
  border-radius: 20px !important;
  box-shadow:
    0 24px 60px rgba(30, 58, 138, 0.085),
    0 4px 16px rgba(15, 23, 42, 0.035) !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: stretch !important;
  overflow-x: hidden !important;
  overflow-y: __CARD_OVERFLOW_Y__ !important;
  flex: 0 0 auto !important;
  scrollbar-width: thin;
  scrollbar-color: #CBD5E1 transparent;
}

section.stMain::-webkit-scrollbar,
[data-testid="stMain"]::-webkit-scrollbar,
[data-testid="stAppScrollToBottomContainer"]::-webkit-scrollbar {
  width: 6px;
}
section.stMain::-webkit-scrollbar-track,
[data-testid="stMain"]::-webkit-scrollbar-track,
[data-testid="stAppScrollToBottomContainer"]::-webkit-scrollbar-track {
  background: transparent;
}
section.stMain::-webkit-scrollbar-thumb,
[data-testid="stMain"]::-webkit-scrollbar-thumb,
[data-testid="stAppScrollToBottomContainer"]::-webkit-scrollbar-thumb {
  background: rgba(148, 163, 184, 0.45);
  border-radius: 999px;
}

/* Inner main content sits cleanly at top; Streamlit's built-in flex spacer pushes stBottom to the card bottom */
[data-testid="stMainBlockContainer"] {
  box-sizing: border-box !important;
  width: 100% !important;
  max-width: 100% !important;
  flex: 0 0 auto !important;
  margin: 0 !important;
  padding: 20px 26px 14px !important;
  background: transparent !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  min-height: 0 !important;
}

/* Seamless bottom typing area INSIDE the unified card */
.stApp [data-testid="stBottom"] {
  position: sticky !important;
  bottom: 0 !important;
  left: 0 !important;
  right: auto !important;
  transform: none !important;
  width: 100% !important;
  max-width: 100% !important;
  margin: 0 !important;
  padding: 0 !important;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.82) 0%, #FFFFFF 22%) !important;
  backdrop-filter: blur(8px) !important;
  z-index: 10 !important;
  flex: 0 0 auto !important;
}

.stApp [data-testid="stBottom"] > div,
.stApp [data-testid="stBottomBlockContainer"] {
  box-sizing: border-box !important;
  width: 100% !important;
  max-width: 100% !important;
  margin: 0 !important;
  background: transparent !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;
}

.stApp [data-testid="stBottomBlockContainer"] {
  padding: 8px 22px 20px !important;
}

/* Outer stChatInput wrapper stays clean; inner > div is the single polished rounded input bar */
.stApp [data-testid="stChatInput"] {
  width: 100% !important;
  max-width: 100% !important;
  margin: 0 !important;
  padding: 0 !important;
  background: transparent !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;
}

.stApp [data-testid="stChatInput"] > div {
  box-sizing: border-box !important;
  width: 100% !important;
  min-height: 54px !important;
  padding: 8px 10px 8px 16px !important;
  background: #FAFBFD !important;
  border: 1.5px solid #D3DCE8 !important;
  border-radius: 14px !important;
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03) !important;
  justify-content: center !important;
  transition:
    border-color 0.22s var(--ai-ease),
    box-shadow 0.22s var(--ai-ease),
    background-color 0.22s var(--ai-ease) !important;
}

.stApp [data-testid="stChatInput"] > div:hover {
  border-color: #B4C3D8 !important;
  background: #FFFFFF !important;
}

.stApp [data-testid="stChatInput"] > div:focus-within {
  background: #FFFFFF !important;
  border-color: #2563EB !important;
  box-shadow:
    0 0 0 3.5px rgba(37, 99, 235, 0.13),
    0 4px 14px rgba(37, 99, 235, 0.08) !important;
}

.stApp [data-testid="stChatInput"] textarea {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
  color: #0F172A !important;
  -webkit-text-fill-color: #0F172A !important;
  caret-color: #2563EB !important;
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
  font-size: 14px !important;
  font-weight: 450 !important;
  line-height: 1.45 !important;
  padding: 4px 4px !important;
}

.stApp [data-testid="stChatInput"] textarea::placeholder {
  color: #94A3B8 !important;
  -webkit-text-fill-color: #94A3B8 !important;
  opacity: 1 !important;
  font-weight: 400 !important;
}

/* Polished, ultra-smooth royal-blue Send button matching target design */
.stApp [data-testid="stChatInputSubmitButton"] {
  width: 36px !important;
  height: 36px !important;
  min-width: 36px !important;
  min-height: 36px !important;
  padding: 0 !important;
  margin: 0 !important;
  border-radius: 10px !important;
  border: 0 !important;
  background: linear-gradient(135deg, #3370FF 0%, #2563EB 100%) !important;
  color: #FFFFFF !important;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.28) !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  cursor: pointer !important;
  transition:
    transform 0.2s var(--ai-ease),
    box-shadow 0.2s var(--ai-ease),
    background 0.2s var(--ai-ease),
    opacity 0.2s var(--ai-ease) !important;
}

.stApp [data-testid="stChatInputSubmitButton"] svg {
  width: 18px !important;
  height: 18px !important;
  color: #FFFFFF !important;
  fill: #FFFFFF !important;
  stroke: none !important;
  transition: transform 0.2s var(--ai-ease) !important;
}

.stApp [data-testid="stChatInputSubmitButton"]:hover:not(:disabled) {
  background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
  transform: translateY(-1px) scale(1.04) !important;
  box-shadow: 0 7px 18px rgba(37, 99, 235, 0.38) !important;
}

.stApp [data-testid="stChatInputSubmitButton"]:hover:not(:disabled) svg {
  transform: translateY(-1px) !important;
}

.stApp [data-testid="stChatInputSubmitButton"]:active:not(:disabled) {
  transform: translateY(0) scale(0.95) !important;
  box-shadow: 0 2px 8px rgba(37, 99, 235, 0.26) !important;
}

.stApp [data-testid="stChatInputSubmitButton"]:disabled {
  background: linear-gradient(135deg, #3B76F6 0%, #2563EB 100%) !important;
  opacity: 0.92 !important;
  color: #FFFFFF !important;
  box-shadow: 0 3px 10px rgba(37, 99, 235, 0.22) !important;
  cursor: default !important;
}

.stApp [data-testid="stChatInputSubmitButton"]:disabled svg {
  color: #FFFFFF !important;
  fill: #FFFFFF !important;
  stroke: none !important;
}

/* Typography & general controls */
.stApp h1, .stApp h2, .stApp h3 {
  color: #0F172A !important;
  font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif !important;
  letter-spacing: -0.025em;
}
.stApp p, .stApp label, .stApp [data-testid="stMarkdownContainer"] {
  color: #334155;
}
.stApp [data-testid="stCaptionContainer"] {
  color: #94A3B8 !important;
  font-size: 12.5px !important;
  margin-top: -6px !important;
}
.stApp [data-testid="stCaptionContainer"] p {
  color: #94A3B8 !important;
  font-size: 12.5px !important;
}

.stApp textarea:not([data-testid="stChatInputTextArea"]),
.stApp input {
  background: #FFFFFF !important;
  color: #0F172A !important;
  -webkit-text-fill-color: #0F172A !important;
  border-color: #CBD5E1 !important;
  border-radius: 10px !important;
}
.stApp textarea:not([data-testid="stChatInputTextArea"])::placeholder,
.stApp input::placeholder {
  color: #94A3B8 !important;
  -webkit-text-fill-color: #94A3B8 !important;
  opacity: 1 !important;
}

/* Top header bar inside the card */
[data-testid="stHorizontalBlock"]:has(.dashboard-topbar) {
  align-items: center !important;
  gap: 8px !important;
}

[data-testid="stHorizontalBlock"]:has(.dashboard-topbar) [data-testid="stColumn"]:last-child [data-testid="stVerticalBlock"] {
  align-items: flex-end !important;
}

.dashboard-topbar {
  display: flex;
  align-items: center;
  gap: 11px;
  padding: 2px 0 4px;
}

.dashboard-brand-mark {
  width: 38px;
  height: 38px;
  flex: 0 0 38px;
  border-radius: 11px;
  background: linear-gradient(135deg, #3370FF 0%, #2563EB 100%);
  color: #FFFFFF;
  display: grid;
  place-items: center;
  box-shadow: 0 6px 16px rgba(37, 99, 235, 0.28);
}

.dashboard-brand-mark svg {
  width: 19px;
  height: 19px;
  fill: none;
  stroke: #FFFFFF;
  stroke-width: 1.9;
  stroke-linecap: round;
  stroke-linejoin: round;
}

.dashboard-brand-copy {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.dashboard-brand-name {
  color: #0F172A;
  font-weight: 700;
  font-size: 15px;
  line-height: 1.15;
  letter-spacing: -0.015em;
}

.dashboard-online {
  display: flex;
  align-items: center;
  gap: 6px;
  color: #64748B;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.08em;
}

.dashboard-online i {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #22C55E;
  box-shadow: 0 0 0 3px rgba(34, 197, 94, 0.18);
}

.dashboard-divider {
  height: 1px;
  border: 0;
  background: #EEF2F7;
  margin: 10px -26px 18px !important;
}

/* Guest demo / account pill button */
.stApp [data-testid="stPopover"] {
  width: 100% !important;
  display: flex !important;
  justify-content: flex-end !important;
}
.stApp [data-testid="stPopover"] > div {
  width: auto !important;
}
.stApp [data-testid="stPopoverButton"] {
  width: auto !important;
  height: 36px !important;
  min-height: 36px !important;
  padding: 0 14px 0 10px !important;
  border-radius: 999px !important;
  background: #F8FAFD !important;
  color: #1E293B !important;
  border: 1px solid #E2E8F0 !important;
  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03) !important;
  font-size: 12.5px !important;
  font-weight: 600 !important;
  display: inline-flex !important;
  align-items: center !important;
  gap: 8px !important;
  transition:
    background-color 0.2s var(--ai-ease),
    border-color 0.2s var(--ai-ease),
    transform 0.2s var(--ai-ease),
    box-shadow 0.2s var(--ai-ease) !important;
}
.stApp [data-testid="stPopoverButton"]::before {
  content: "";
  width: 20px;
  height: 20px;
  flex: 0 0 20px;
  border-radius: 50%;
  background-color: #E8F0FE;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%232563EB' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='8.5' r='3.5'/%3E%3Cpath d='M5.5 20a6.5 6.5 0 0 1 13 0'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: center;
  background-size: 12px 12px;
}
.stApp [data-testid="stPopoverButton"]:hover {
  background: #EFF6FF !important;
  border-color: #BFDBFE !important;
  transform: translateY(-1px) !important;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.1) !important;
}
.stApp [data-testid="stPopoverButton"]:active {
  transform: translateY(0) scale(0.97) !important;
}
.stApp [data-testid="stPopoverButton"] * {
  color: #1E293B !important;
  font-size: 12.5px !important;
  font-weight: 600 !important;
}
.stApp [data-testid="stPopoverButton"] [aria-hidden="true"] {
  display: none !important;
}
[data-testid="stPopoverBody"] {
  background: #FFFFFF !important;
  border: 1px solid #E2E8F0 !important;
  border-radius: 14px !important;
  box-shadow: 0 16px 36px rgba(15, 23, 42, 0.12) !important;
}

/* Intro subtitle & free avatar minutes badge */
.dashboard-page-heading {
  padding: 0 0 8px;
}
.dashboard-page-heading h1,
.dashboard-eyebrow {
  display: none;
}
.dashboard-page-heading p {
  margin: 0;
  color: #475569 !important;
  font-size: 14.5px;
  line-height: 1.55;
  font-weight: 400;
}

.dashboard-minutes {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  margin: 2px 0 12px;
  padding: 6px 12px;
  border: 1px solid #E2E8F0;
  border-radius: 999px;
  background: #F8FAFD;
  color: #475569;
  font-size: 11.5px;
  font-weight: 500;
  box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
}
.dashboard-minutes svg {
  width: 13px;
  height: 13px;
  flex: 0 0 13px;
  fill: none;
  stroke: #64748B;
  stroke-width: 1.9;
}
.dashboard-minutes strong {
  color: #0F172A;
  font-weight: 700;
}

/* Chat rows, avatars, and bubbles matching target design */
@keyframes bubbleFadeIn {
  from {
    opacity: 0;
    transform: translateY(6px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.dashboard-chat-row {
  display: flex;
  align-items: center;
  gap: 11px;
  margin: 8px 0 12px;
  animation: bubbleFadeIn 0.28s var(--ai-ease) both;
}
.dashboard-chat-row.user {
  flex-direction: row-reverse;
}

.dashboard-chat-avatar {
  flex: 0 0 34px;
  width: 34px;
  height: 34px;
  border-radius: 50%;
  background: linear-gradient(135deg, #3370FF 0%, #2563EB 100%);
  color: #FFFFFF;
  display: grid;
  place-items: center;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: -0.01em;
  box-shadow: 0 5px 14px rgba(37, 99, 235, 0.28);
}

.dashboard-user-avatar {
  background: #F4F7FC;
  border: 1px solid #E2E8F0;
  box-shadow: none;
  color: #475569;
}
.dashboard-user-avatar svg {
  width: 16px;
  height: 16px;
  fill: none;
  stroke: #475569;
  stroke-width: 1.7;
  stroke-linecap: round;
  stroke-linejoin: round;
}

.dashboard-chat-body {
  max-width: min(440px, 84%);
}

.dashboard-chat-bubble {
  padding: 12px 16px;
  border: 1px solid rgba(226, 232, 240, 0.75);
  border-radius: 16px 16px 16px 6px;
  background: #F2F5FA;
  color: #1E293B;
  font-size: 14px;
  line-height: 1.5;
  font-weight: 450;
  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.02);
}

.dashboard-chat-name {
  margin: 0 0 4px;
  color: #2563EB !important;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  line-height: 1.2;
}

.dashboard-chat-row.user .dashboard-chat-name {
  display: none;
}

.dashboard-chat-row.user .dashboard-chat-bubble {
  padding: 10px 18px;
  border: 0;
  border-radius: 18px 18px 6px 18px;
  background: linear-gradient(135deg, #306EFF 0%, #2563EB 100%);
  color: #FFFFFF;
  font-weight: 500;
  box-shadow: 0 6px 18px rgba(37, 99, 235, 0.28);
}

.dashboard-typing {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #64748B;
  font-size: 13px;
  font-weight: 500;
}
.dashboard-typing-dots {
  display: inline-flex;
  gap: 3px;
}
.dashboard-typing-dots i {
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: #2563EB;
  animation: typing-pulse 1s infinite ease-in-out;
}
.dashboard-typing-dots i:nth-child(2) { animation-delay: 0.15s; }
.dashboard-typing-dots i:nth-child(3) { animation-delay: 0.3s; }
@keyframes typing-pulse {
  0%, 60%, 100% { opacity: 0.35; transform: translateY(0); }
  30% { opacity: 1; transform: translateY(-3px); }
}

/* Polished primary & secondary action buttons across all screens */
.stApp [data-testid="stButton"] button,
.stApp [data-testid="stFormSubmitButton"] button,
.stApp [data-testid="stLinkButton"] a {
  min-height: 44px !important;
  border-radius: 11px !important;
  border: 1px solid #2563EB !important;
  background: linear-gradient(135deg, #3370FF 0%, #2563EB 100%) !important;
  color: #FFFFFF !important;
  font-weight: 600 !important;
  font-size: 14px !important;
  box-shadow: 0 6px 16px rgba(37, 99, 235, 0.22) !important;
  transition:
    transform 0.2s var(--ai-ease),
    box-shadow 0.2s var(--ai-ease),
    background 0.2s var(--ai-ease),
    border-color 0.2s var(--ai-ease) !important;
}
.stApp [data-testid="stButton"] button *,
.stApp [data-testid="stFormSubmitButton"] button *,
.stApp [data-testid="stLinkButton"] a * {
  color: #FFFFFF !important;
}
.stApp [data-testid="stButton"] button:hover:not(:disabled),
.stApp [data-testid="stFormSubmitButton"] button:hover:not(:disabled),
.stApp [data-testid="stLinkButton"] a:hover {
  background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
  border-color: #1D4ED8 !important;
  transform: translateY(-1px) !important;
  box-shadow: 0 9px 22px rgba(37, 99, 235, 0.3) !important;
}
.stApp [data-testid="stButton"] button:active:not(:disabled),
.stApp [data-testid="stFormSubmitButton"] button:active:not(:disabled),
.stApp [data-testid="stLinkButton"] a:active {
  transform: translateY(0) scale(0.98) !important;
}
.stApp [data-testid="stButton"] button:disabled {
  background: #E2E8F0 !important;
  border-color: #CBD5E1 !important;
  color: #94A3B8 !important;
  box-shadow: none !important;
  transform: none !important;
}
.stApp [data-testid="stButton"] button:disabled * {
  color: #94A3B8 !important;
}

.stApp .st-key-dashboard_start_over button,
.stApp .st-key-dashboard_logout button,
.stApp .st-key-dashboard_exit_demo button {
  background: #FFFFFF !important;
  color: #334155 !important;
  border-color: #CBD5E1 !important;
  box-shadow: none !important;
}
.stApp .st-key-dashboard_start_over button:hover,
.stApp .st-key-dashboard_logout button:hover,
.stApp .st-key-dashboard_exit_demo button:hover {
  background: #F8FAFC !important;
  border-color: #94A3B8 !important;
  box-shadow: 0 3px 10px rgba(15, 23, 42, 0.06) !important;
}
.stApp .st-key-dashboard_start_over button *,
.stApp .st-key-dashboard_logout button *,
.stApp .st-key-dashboard_exit_demo button * {
  color: #334155 !important;
}

/* File uploader, metrics, expanders */
.stApp [data-testid="stFileUploader"] {
  background: #FAFBFD !important;
  border: 1.5px dashed #93C5FD !important;
  border-radius: 14px !important;
  padding: 14px !important;
  transition: border-color 0.2s var(--ai-ease), background-color 0.2s var(--ai-ease) !important;
}
.stApp [data-testid="stFileUploader"]:hover {
  border-color: #2563EB !important;
  background: #F5F9FF !important;
}
.stApp [data-testid="stFileUploader"] section {
  background: transparent !important;
  border: 0 !important;
}
.stApp [data-testid="stMetric"] {
  background: #F8FAFD !important;
  border: 1px solid #E2E8F0 !important;
  border-radius: 14px !important;
  padding: 18px !important;
}
.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricValue"] {
  color: #0F172A !important;
}
.stApp [data-testid="stExpander"] {
  background: #FFFFFF !important;
  border: 1px solid #E2E8F0 !important;
  border-radius: 12px !important;
}
.stApp [data-testid="stExpander"] summary {
  color: #0F172A !important;
}

@media (max-width: 640px) {
  [data-testid="stAppViewContainer"] > div:has(.stMain) {
    padding: 10px !important;
  }
  section.stMain,
  [data-testid="stMain"],
  [data-testid="stAppScrollToBottomContainer"] {
    width: calc(100vw - 20px) !important;
    height: calc(100dvh - 20px) !important;
    min-height: calc(100dvh - 20px) !important;
    max-height: calc(100dvh - 20px) !important;
    overflow-y: auto !important;
    border-radius: 16px !important;
  }
  [data-testid="stMainBlockContainer"] {
    padding: 16px 16px 12px !important;
  }
  .stApp [data-testid="stBottomBlockContainer"] {
    padding: 8px 14px 14px !important;
  }
  .dashboard-divider {
    margin: 8px -16px 14px !important;
  }
  .dashboard-chat-body {
    max-width: calc(100% - 46px);
  }
}
</style>
"""
        .replace("__VIEW_ALIGN__", view_align)
        .replace("__VIEW_OVERFLOW__", view_overflow)
        .replace("__CARD_WIDTH__", card_width)
        .replace("__CARD_HEIGHT__", card_height)
        .replace("__CARD_MIN_HEIGHT__", card_min_height)
        .replace("__CARD_MAX_HEIGHT__", card_max_height)
        .replace("__CARD_OVERFLOW_Y__", card_overflow_y),
        unsafe_allow_html=True,
    )


# Show the persistent account controls above the dashboard content.
def show_dashboard_topbar():
    columns = st.columns([3, 1.15])
    with columns[0]:
        st.markdown(
            '<div class="dashboard-topbar"><span class="dashboard-brand-mark">'
            '<svg viewBox="0 0 24 24"><path d="M12 3v18M3 12h18"/><circle cx="12" cy="12" r="5"/></svg></span>'
            '<span class="dashboard-brand-copy"><span class="dashboard-brand-name">AI Interviewer</span>'
            '<span class="dashboard-online"><i></i> ARIA IS ONLINE</span></span></div>',
            unsafe_allow_html=True,
        )
    with columns[1]:
        account = st.session_state.get("account")
        label = "Guest demo" if st.session_state.get("demo") else account["name"]
        with st.popover(label):
            st.caption(
                "Demo workspace"
                if st.session_state.get("demo")
                else f"Signed in as {account['email']}"
            )
            if st.session_state.get("step") != "name" and st.button(
                "Start over", key="dashboard_start_over"
            ):
                reset_session()
                st.rerun()
            if st.session_state.get("demo"):
                if st.button("Exit demo", key="dashboard_exit_demo"):
                    st.session_state["authenticated"] = False
                    st.session_state["demo"] = False
                    st.session_state["account"] = None
                    st.query_params["mode"] = "landing"
                    st.rerun()
            elif account and st.button("Log out", key="dashboard_logout"):
                st.session_state["authenticated"] = False
                st.session_state["demo"] = False
                st.session_state["account"] = None
                st.query_params["mode"] = "landing"
                st.rerun()
    st.markdown('<hr class="dashboard-divider">', unsafe_allow_html=True)


# Check free avatar minutes once per browser session.
def check_free_minutes_once():
    if not st.session_state["minutes_checked"]:
        st.session_state["minutes_checked"] = True
        with st.spinner("Checking free avatar minutes..."):
            try:
                st.session_state["minutes_left"] = avatar.get_minutes_left()
            except Exception:
                st.session_state["minutes_left"] = None


# Show the title and subtitle shared by the welcome and role screens.
def show_title():
    st.markdown(
        '<div class="dashboard-page-heading"><div class="dashboard-eyebrow">PERSONAL PRACTICE WORKSPACE</div>'
        '<h1>AI Interviewer</h1>'
        '<p>Practise a real interview with an AI video interviewer. It takes about 5 minutes.</p></div>',
        unsafe_allow_html=True,
    )


# Show the persistent free avatar minutes pill.
def show_minutes_pill():
    minutes = st.session_state["minutes_left"]
    if isinstance(minutes, int):
        st.markdown(
            '<div class="dashboard-minutes"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/>'
            '<path d="M12 7v5l3 2"/></svg>Free avatar minutes left this month: '
            f"<strong>{minutes}</strong></div>",
            unsafe_allow_html=True,
        )
        if minutes < 2:
            st.warning("The free avatar minutes for this month are used up. You can still practise in Text mode.")
    else:
        st.markdown(
            '<div class="dashboard-minutes"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/>'
            '<path d="M12 7v5l3 2"/></svg>Free avatar minutes left this month: '
            '<strong>unknown</strong></div>',
            unsafe_allow_html=True,
        )


# Build a safe styled HTML bubble for Aria or the candidate.
def chat_bubble_html(role, message, typing=False):
    safe_message = html.escape(message)
    if typing:
        safe_message = (
            '<span class="dashboard-typing">Aria is typing...'
            '<span class="dashboard-typing-dots"><i></i><i></i><i></i></span></span>'
        )
    if role == "assistant":
        avatar_html = '<div class="dashboard-chat-avatar">A</div>'
        name_html = '<div class="dashboard-chat-name">ARIA · AI INTERVIEWER</div>'
        row_class = "assistant"
    else:
        avatar_html = (
            '<div class="dashboard-chat-avatar dashboard-user-avatar">'
            '<svg viewBox="0 0 24 24"><circle cx="12" cy="8.5" r="3.5"/>'
            '<path d="M5.5 20a6.5 6.5 0 0 1 13 0"/></svg></div>'
        )
        name_html = ""
        row_class = "user"
    return (
        f'<div class="dashboard-chat-row {row_class}">{avatar_html}'
        f'<div class="dashboard-chat-body">'
        f'<div class="dashboard-chat-bubble">{name_html}{safe_message}</div></div></div>'
    )


# Show an Aria message with a one-time typing indicator.
def show_aria_message(message):
    seen = st.session_state["aria_typing_seen"]
    placeholder = st.empty()
    if message not in seen:
        placeholder.markdown(
            chat_bubble_html("assistant", message, typing=True),
            unsafe_allow_html=True,
        )
        time.sleep(1.25)
        seen.append(message)
    placeholder.markdown(
        chat_bubble_html("assistant", message),
        unsafe_allow_html=True,
    )


# Show a single stored chat bubble.
def show_chat_bubble(message):
    if message["who"] == "assistant":
        show_aria_message(message["text"])
    else:
        st.markdown(
            chat_bubble_html("user", message["text"]),
            unsafe_allow_html=True,
        )


# Render all earlier chat bubbles.
def show_chat():
    for message in st.session_state["chat"]:
        show_chat_bubble(message)


# Show the name entry screen.
def show_name_screen():
    show_title()
    check_free_minutes_once()
    show_minutes_pill()

    show_aria_message("Hi! What's your name?")
    name = st.chat_input("Type your name and press Enter")
    if name is not None:
        extracted_name = utils.extract_name(name)
        if not extracted_name:
            st.error("Please type your name so I know what to call you.")
            return
        st.session_state["name"] = extracted_name
        st.session_state["chat"].append({"who": "assistant", "text": "Hi! What's your name?"})
        st.session_state["chat"].append({"who": "user", "text": utils.clean_one_line(name, 80)})
        st.session_state["step"] = "role"
        st.rerun()


# Show the role entry screen.
def show_role_screen():
    show_title()
    show_minutes_pill()
    show_chat()
    show_aria_message(
        f"Nice to meet you, {st.session_state['name']}! Which role are you applying for?"
    )
    st.caption("For example: AI Engineer, Software Developer")
    role = st.chat_input("Type the role, for example AI Engineer")
    if role is not None:
        extracted_role = utils.extract_role(role)
        if not extracted_role:
            st.error("Please type the role you are applying for.")
            return
        st.session_state["role"] = extracted_role
        st.session_state["chat"].append({"who": "assistant", "text": f"Nice to meet you, {st.session_state['name']}! Which role are you applying for?"})
        st.session_state["chat"].append({"who": "user", "text": utils.clean_one_line(role, 80)})
        st.session_state["step"] = "resume"
        st.rerun()


# Read and validate the uploaded resume PDF.
def process_resume_upload():
    try:
        with st.spinner("Reading your resume..."):
            resume_text = utils.read_resume(st.session_state["uploaded_resume"])
        st.session_state["resume_text"] = resume_text
    except Exception as error:
        st.error(str(error))
        return
    process_questions_again()


# Write questions once or repeat only this question-writing step.
def process_questions_again():
    try:
        with st.spinner("Writing your interview questions..."):
            questions = ai_helpers.make_questions(
                st.session_state["role"], st.session_state["resume_text"]
            )
        st.session_state["questions"] = questions
        st.session_state["chat"].append(
            {"who": "assistant", "text": f"Your 3 questions are ready, {st.session_state['name']}."}
        )
        st.session_state["step"] = "choose"
        st.rerun()
    except Exception as error:
        st.error(str(error))
        if st.button("Try again"):
            process_questions_again()


# Show the PDF upload screen.
def show_resume_screen():
    show_title()
    show_chat()
    show_aria_message("Great. Please upload your resume as a PDF.")
    uploaded = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)", type=["pdf"]
    )
    if uploaded is not None:
        st.session_state["uploaded_resume"] = uploaded
    continue_ready = uploaded is not None
    if st.button("Continue", disabled=not continue_ready):
        process_resume_upload()
    st.caption(
        "Your resume text is sent to an AI service to write your questions. "
        "This app does not store it anywhere."
    )


# Show the video-versus-text choice screen.
def show_choose_screen():
    show_title()
    show_chat()
    show_aria_message("How would you like to take the interview?")

    columns = st.columns(2)
    minutes = st.session_state["minutes_left"]
    video_disabled = isinstance(minutes, int) and minutes < 2

    with columns[0]:
        start_video = st.button("Start video interview", disabled=video_disabled)
        st.caption(
            "Uses up to 2 free avatar minutes. "
            "Allow your microphone when the browser asks."
        )
        if video_disabled:
            st.error("The free avatar minutes for this month are used up. You can still practise in Text mode.")
    with columns[1]:
        use_text = st.button("Use text mode")
        st.caption("Same 3 questions, but you type your answers.")

    if start_video:
        try:
            with st.spinner("Getting your video interviewer ready..."):
                agent_id = avatar.create_interviewer(
                    st.session_state["name"],
                    st.session_state["role"],
                    st.session_state["questions"],
                )
            st.session_state["agent_id"] = agent_id
            st.session_state["mode"] = "video"
            st.session_state["step"] = "video"
            st.rerun()
        except Exception as error:
            st.error(str(error))
    if use_text:
        st.session_state["mode"] = "text"
        st.session_state["step"] = "text"
        st.rerun()


# Embed the selected Beyond Presence interviewer.
def show_video_screen():
    st.title(f"Your interview, {st.session_state['name']}")
    st.write(
        "Allow your microphone when your browser asks. The interviewer will greet you "
        "and ask 3 short questions, one at a time. Speak your answer, then wait for "
        "the next question. The interview lasts about 90 seconds and ends by itself "
        "after at most 2 minutes."
    )
    agent_id = st.session_state["agent_id"]
    frame = (
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>'
    )
    import streamlit.components.v1 as components
    components.html(frame, height=620)
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview"):
        st.session_state["step"] = "scoring"
        st.rerun()


# Show all three text interview questions.
def show_text_screen():
    st.title(f"Text interview for {st.session_state['role']}")
    st.write("Answer each question in a few sentences.")
    answers = []
    for index, question in enumerate(st.session_state["questions"], start=1):
        st.markdown(f"**Question {index} of 3: {question}**")
        answers.append(
            st.text_area(
                f"Question {index}",
                height=150,
                placeholder="Type your answer here",
                label_visibility="hidden",
                key=f"text_answer_{index}",
            )
        )
    if st.button("Submit my answers"):
        if not any(answer.strip() for answer in answers):
            st.error("Please answer at least one question before submitting.")
            return
        st.session_state["answers"] = [answer.strip() for answer in answers]
        st.session_state["step"] = "scoring"
        st.rerun()


# Repeat the video transcript collection screen.
def retry_scoring():
    st.session_state["step"] = "scoring"
    st.rerun()


# Show transcript collection and interview scoring.
def show_scoring_screen():
    conversation = ""
    if st.session_state["mode"] == "video":
        try:
            with st.spinner("Collecting what was said in your interview..."):
                conversation = avatar.get_conversation_text(st.session_state["agent_id"])
            st.session_state["conversation_text"] = conversation
        except Exception as error:
            st.error(str(error))
            columns = st.columns(2)
            with columns[0]:
                if str(error) == "I didn't hear any answers in the interview. You can try the video interview again or use Text mode.":
                    if st.button("Try the video interview again"):
                        st.session_state["step"] = "choose"
                        st.rerun()
                elif st.button("Try again"):
                    retry_scoring()
            with columns[1]:
                if st.button("Use text mode"):
                    st.session_state["mode"] = "text"
                    st.session_state["step"] = "text"
                    st.rerun()
            return
    else:
        parts = []
        for index, (question, answer) in enumerate(
            zip(st.session_state["questions"], st.session_state["answers"]), start=1
        ):
            parts.append(f"Question {index}: {question} Answer {index}: {answer}")
        conversation = "\n".join(parts)

    try:
        with st.spinner("Scoring your answers..."):
            result = ai_helpers.score_interview(
                st.session_state["role"],
                st.session_state["resume_text"],
                st.session_state["questions"],
                conversation,
            )
        st.session_state["result"] = result
        st.session_state["interview_score"] = round(
            sum(answer["score"] for answer in result["answers"]) / 30 * 100
        )
        st.session_state["step"] = "scorecard"
        st.rerun()
    except Exception as error:
        st.error(str(error))
        if st.button("Try again"):
            retry_scoring()


# Show the final interview scorecard.
def show_scorecard_screen():
    st.title("Your interview scorecard")
    st.caption(f"{st.session_state['name']} · {st.session_state['role']}")

    columns = st.columns(2)
    with columns[0]:
        st.metric("Interview score", f"{st.session_state['interview_score']} / 100")
    with columns[1]:
        st.metric(
            "Resume fit for this role",
            f"{st.session_state['result']['resume_fit_percent']}%",
        )

    st.subheader("How you did, question by question")
    for index, answer in enumerate(st.session_state["result"]["answers"], start=1):
        title = f"Q{index}: {answer['question']}  ·  {answer['score']}/10"
        with st.expander(title):
            st.write("What you said:")
            st.write(answer["summary"])
            st.write("What was missing:")
            if answer["missing"]:
                for missing in answer["missing"]:
                    st.write(f"- {missing}")
            else:
                st.write("Nothing important was missing.")

    st.subheader("Skills missing from your resume")
    for skill in st.session_state["result"]["missing_skills"]:
        st.write(f"- {skill}")

    st.subheader("One project to add to your resume")
    st.markdown(
        f"<div style='background:#EFF6FF;border:1px solid #DBEAFE;border-radius:12px;padding:16px;color:#1E293B;'>"
        f"{st.session_state['result']['project_idea']}</div>",
        unsafe_allow_html=True,
    )
    if st.button("Start a new interview"):
        reset_session()
        st.rerun()


# Route to the selected interview screen.
def run_dashboard():
    initialise_session()

    dashboard_css()
    show_dashboard_topbar()
    current_step = st.session_state["step"]

    if current_step == "name":
        try:
            show_name_screen()
        except Exception:
            st.error("Something went wrong. Please click Start over and try again.")
    elif current_step == "role":
        try:
            show_role_screen()
        except Exception:
            st.error("Something went wrong. Please click Start over and try again.")
    elif current_step == "resume":
        try:
            show_resume_screen()
        except Exception:
            st.error("Something went wrong. Please click Start over and try again.")
    elif current_step == "choose":
        try:
            show_choose_screen()
        except Exception:
            st.error("Something went wrong. Please click Start over and try again.")
    elif current_step == "video":
        try:
            show_video_screen()
        except Exception:
            st.error("Something went wrong. Please click Start over and try again.")
    elif current_step == "text":
        try:
            show_text_screen()
        except Exception:
            st.error("Something went wrong. Please click Start over and try again.")
    elif current_step == "scoring":
        try:
            show_scoring_screen()
        except Exception:
            st.error("Something went wrong. Please click Start over and try again.")
    elif current_step == "scorecard":
        try:
            show_scorecard_screen()
        except Exception:
            st.error("Something went wrong. Please click Start over and try again.")


