import streamlit as st

# Return a small line icon for a landing-page feature.
def landing_icon(name):
    icons = {
        "chat": '<svg viewBox="0 0 24 24"><path d="M21 15a4 4 0 0 1-4 4H8l-5 3V7a4 4 0 0 1 4-4h10a4 4 0 0 1 4 4z"/></svg>',
        "file": '<svg viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg>',
        "user": '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
        "video": '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="13" height="14" rx="2"/><path d="m16 10 5-3v10l-5-3z"/></svg>',
        "chart": '<svg viewBox="0 0 24 24"><path d="M3 3v18h18M7 16l4-5 4 3 5-7"/></svg>',
        "mic": '<svg viewBox="0 0 24 24"><rect x="9" y="2" width="6" height="12" rx="3"/><path d="M5 10a7 7 0 0 0 14 0M12 17v5M8 22h8"/></svg>',
        "check": '<svg viewBox="0 0 24 24"><path d="m5 12 4 4L19 6"/></svg>',
        "target": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/></svg>',
        "spark": '<svg viewBox="0 0 24 24"><path d="m12 3 1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/></svg>',
    }
    return icons.get(name, icons["chat"])


# Add page-specific CSS for the blue-and-white landing page.
def landing_css():
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
html {scroll-behavior:smooth;}
body {overflow-x:hidden;}
.stApp {background:#FFFFFF !important;font-family:Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;color:#111827;}
[data-testid="stHeader"] {
  height:72px!important;
  min-height:72px!important;
  top:0!important;
  z-index:100!important;
  background:#FFFFFF!important;
  border-bottom:1px solid #E2E8F0!important;
  box-shadow:0 1px 8px rgba(15,23,42,.04)!important;
}
[data-testid="stToolbar"] {display:none!important;}
[data-testid="stDecoration"] {display:none!important;}
.block-container {max-width:1180px!important;padding:0 28px 48px!important;}
.block-container:before {content:"";display:block;height:72px;}
.ai-lp {width:100%;overflow:hidden;}
.ai-lp a {text-decoration:none;}
.ai-lp-nav {position:fixed;z-index:2000!important;top:0;left:0;right:0;height:72px;background:#FFFFFF!important;
  backdrop-filter:blur(10px);border-bottom:1px solid #E2E8F0;}
.ai-lp-nav-inner {max-width:1180px;height:72px;margin:auto;padding:0 28px;display:flex;align-items:center;justify-content:space-between;}
.ai-lp-logo {display:flex;align-items:center;gap:10px;font-size:18px;font-weight:800;color:#0F172A;}
.ai-lp-logo-mark {width:38px;height:38px;border-radius:11px;background:#2563EB;display:grid;place-items:center;color:white;}
.ai-lp-logo-mark svg {width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.8;}
.ai-lp-links {display:flex;align-items:center;gap:28px;}
.ai-lp-links a {font-size:14px;font-weight:600;color:#64748B;}
.ai-lp-links a:hover {color:#2563EB;}
.ai-lp-nav-actions {display:flex;align-items:center;gap:10px;}
.ai-lp-login {height:46px;display:inline-flex;align-items:center;padding:0 12px;color:#334155!important;
  font-size:14px;font-weight:700;}
.ai-lp-login:hover {color:#2563EB!important;}
.ai-lp-btn {display:inline-flex!important;align-items:center;justify-content:center;gap:8px;height:46px;padding:0 20px;
  border-radius:10px;background:#2563EB!important;color:white!important;font-size:14px;font-weight:700;
  border:1px solid #2563EB!important;box-shadow:0 8px 20px rgba(37,99,235,.16);transition:.18s ease;}
.ai-lp-btn:hover {background:#1D4ED8!important;border-color:#1D4ED8!important;transform:translateY(-1px);}
.ai-lp-btn-secondary {background:white!important;color:#1E293B!important;border:1px solid #CBD5E1!important;box-shadow:none;}
.ai-lp-btn-secondary:hover {background:#F8FAFC!important;border-color:#94A3B8!important;}
.ai-lp-hero {display:grid;grid-template-columns:1fr 1.08fr;gap:64px;align-items:center;padding:82px 0 74px;}
.ai-lp-eyebrow {display:inline-flex;align-items:center;gap:8px;padding:7px 11px;border:1px solid #DBEAFE;border-radius:8px;
  background:#EFF6FF;color:#2563EB;font-size:12px;font-weight:800;letter-spacing:.12em;}
.ai-lp h1 {margin:22px 0 18px;font-size:58px;line-height:1.03;letter-spacing:-.045em;color:#0F172A;}
.ai-lp h1 span {color:#2563EB;}
.ai-lp-lead {max-width:580px;margin:0 0 28px;font-size:19px;line-height:1.65;color:#64748B;}
.ai-lp-actions {display:flex;gap:12px;align-items:center;}
.ai-lp-trust {margin-top:18px;color:#64748B;font-size:13px;font-weight:600;}
.ai-lp-preview {position:relative;padding:16px;border:1px solid #DBEAFE;border-radius:18px;
  background:linear-gradient(145deg,#EFF6FF,#FFFFFF);box-shadow:0 24px 60px rgba(15,23,42,.12);}
.ai-lp-window {overflow:hidden;border:1px solid #D9E2F0;border-radius:13px;background:#FFFFFF;}
.ai-lp-window-top {height:46px;padding:0 14px;border-bottom:1px solid #E8EEF5;display:flex;align-items:center;gap:7px;}
.ai-lp-dot {width:8px;height:8px;border-radius:50%;background:#CBD5E1;}
.ai-lp-window-status {margin-left:auto;font-size:11px;font-weight:700;color:#2563EB;background:#EFF6FF;padding:6px 8px;border-radius:6px;}
.ai-lp-interview {padding:14px 14px 10px;display:grid;grid-template-columns:1fr 1fr;gap:10px;min-height:230px;}
.ai-lp-video-tile {position:relative;height:206px;border-radius:10px;border:1px solid #CBD5E1;overflow:hidden;}
.ai-lp-ai-tile {background:linear-gradient(145deg,#172554,#1E293B);display:flex;align-items:flex-end;justify-content:center;}
.ai-lp-ai-tile:after {content:"";position:absolute;inset:auto -30% -58px;height:150px;border-radius:50%;
  background:rgba(148,163,184,.32);}
.ai-lp-ai-headset {position:absolute;z-index:2;top:42px;width:58px;height:58px;border-radius:50%;
  background:#BFDBFE;border:5px solid #93C5FD;box-shadow:0 0 0 5px rgba(30,64,175,.18);}
.ai-lp-ai-headset:before {content:"";position:absolute;width:56px;height:25px;left:-4px;top:-19px;border:5px solid #93C5FD;
  border-bottom:0;border-radius:32px 32px 0 0;}
.ai-lp-ai-headset:after {content:"";position:absolute;width:7px;height:7px;left:14px;top:25px;border-radius:50%;
  background:#1E293B;box-shadow:18px 0 0 #1E293B;}
.ai-lp-candidate-tile {background:linear-gradient(145deg,#CBD5E1,#E2E8F0);display:flex;align-items:flex-end;justify-content:center;}
.ai-lp-candidate-head {position:absolute;z-index:2;top:54px;width:58px;height:58px;border-radius:50%;
  background:#FFFFFF;box-shadow:0 8px 18px rgba(51,65,85,.08);}
.ai-lp-candidate-body {position:absolute;z-index:2;bottom:-58px;width:170px;height:126px;border-radius:90px 90px 0 0;
  background:#64748B;}
.ai-lp-tile-label {position:absolute;z-index:5;left:8px;bottom:8px;padding:5px 7px;border-radius:5px;
  background:#0F172A;color:#FFFFFF;font-size:9px;font-weight:800;}
.ai-lp-ai-tile .ai-lp-tile-label {background:#2563EB;}
.ai-lp-conversation {margin:0 14px 14px;padding:13px 14px;border:1px solid #DBEAFE;border-radius:9px;background:#FFFFFF;}
.ai-lp-live-label {font-size:10px;font-weight:800;letter-spacing:.08em;color:#2563EB;margin-bottom:5px;}
.ai-lp-question {font-size:12px;line-height:1.45;font-weight:700;color:#111827;}
.ai-lp-score-float {position:absolute;right:-20px;bottom:-24px;width:168px;padding:14px 15px;border:1px solid #E2E8F0;
  border-radius:12px;background:white;box-shadow:0 14px 35px rgba(15,23,42,.14);}
.ai-lp-score-float small {display:block;color:#64748B;font-size:11px;font-weight:600;}
.ai-lp-score-float strong {display:block;margin-top:4px;color:#2563EB;font-size:20px;}
.ai-lp-value-strip {display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid #E2E8F0;border-bottom:1px solid #E2E8F0;
  margin-bottom:82px;}
.ai-lp-value {min-height:84px;display:flex;align-items:center;justify-content:center;gap:10px;border-right:1px solid #E2E8F0;
  font-size:13px;font-weight:700;color:#334155;}
.ai-lp-value:last-child {border-right:none;}
.ai-lp-value svg {width:18px;height:18px;fill:none;stroke:#2563EB;stroke-width:2;}
.ai-lp-section {padding:82px 0;}
.ai-lp-section-head {max-width:760px;margin:0 auto 42px;text-align:center;}
.ai-lp-section h2 {margin:0 0 14px;font-size:40px;line-height:1.12;letter-spacing:-.035em;color:#0F172A;}
.ai-lp-section-head p {margin:0;color:#64748B;font-size:17px;line-height:1.65;}
.ai-lp-card-grid {display:grid;grid-template-columns:repeat(3,1fr);gap:18px;}
.ai-lp-card {padding:26px;border:1px solid #E2E8F0;border-radius:14px;background:white;transition:.18s ease;}
.ai-lp-card:hover {transform:translateY(-3px);box-shadow:0 16px 34px rgba(15,23,42,.08);}
.ai-lp-card-icon {width:42px;height:42px;border-radius:10px;background:#EFF6FF;color:#2563EB;display:grid;place-items:center;margin-bottom:18px;}
.ai-lp-card-icon svg {width:21px;height:21px;fill:none;stroke:currentColor;stroke-width:1.8;}
.ai-lp-card h3 {margin:0 0 9px;font-size:17px;color:#111827;}
.ai-lp-card p {margin:0;color:#64748B;font-size:14px;line-height:1.65;}
.ai-lp-solution {margin-top:26px;padding:22px 26px;border-left:4px solid #2563EB;border-radius:0 10px 10px 0;background:#EFF6FF;
  text-align:center;font-size:17px;font-weight:700;color:#1E293B;}
.ai-lp-steps {display:grid;grid-template-columns:repeat(4,1fr);gap:16px;position:relative;}
.ai-lp-step {padding:22px;border:1px solid #E2E8F0;border-radius:14px;background:#F8FAFC;}
.ai-lp-step-top {display:flex;justify-content:space-between;align-items:center;margin-bottom:38px;}
.ai-lp-step-num {font-size:12px;font-weight:800;color:#2563EB;}
.ai-lp-step-icon {width:38px;height:38px;border-radius:9px;background:white;border:1px solid #DBEAFE;display:grid;place-items:center;color:#2563EB;}
.ai-lp-step-icon svg {width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:1.8;}
.ai-lp-step h3 {min-height:44px;margin:0 0 8px;font-size:16px;color:#111827;}
.ai-lp-step p {margin:0;font-size:13px;line-height:1.65;color:#64748B;}
.ai-lp-modes {display:grid;grid-template-columns:repeat(2,1fr);gap:20px;}
.ai-lp-mode {overflow:hidden;border:1px solid #E2E8F0;border-radius:16px;background:white;}
.ai-lp-mode-visual {height:230px;padding:22px;background:#F8FAFC;border-bottom:1px solid #E2E8F0;display:flex;align-items:center;justify-content:center;}
.ai-lp-mode-body {padding:26px;}
.ai-lp-mode-body h3 {margin:0 0 8px;font-size:22px;color:#111827;}
.ai-lp-mode-body>p {margin:0 0 18px;color:#64748B;font-size:14px;line-height:1.65;}
.ai-lp-feature-list {list-style:none;margin:0 0 22px;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:10px;}
.ai-lp-feature-list li {display:flex;align-items:center;gap:7px;font-size:13px;font-weight:600;color:#334155;}
.ai-lp-feature-list svg {width:15px;height:15px;fill:none;stroke:#2563EB;stroke-width:2.4;}
.ai-lp-video-ui {width:100%;height:180px;border:1px solid #D9E2F0;border-radius:12px;background:white;display:grid;grid-template-columns:1.4fr .6fr;gap:8px;padding:8px;}
.ai-lp-video-main {border-radius:8px;background:linear-gradient(145deg,#DBEAFE,#93C5FD);display:flex;align-items:flex-end;justify-content:center;}
.ai-lp-video-person {width:74px;height:118px;border-radius:38px 38px 10px 10px;background:#1E293B;}
.ai-lp-video-side {display:grid;gap:8px;}
.ai-lp-video-side span {border-radius:8px;background:#E2E8F0;}
.ai-lp-chat-ui {width:100%;height:180px;border:1px solid #D9E2F0;border-radius:12px;background:white;padding:14px;}
.ai-lp-chat-row {display:flex;gap:8px;margin-bottom:10px;}
.ai-lp-chat-row.user {justify-content:flex-end;}
.ai-lp-chat-dot {width:26px;height:26px;border-radius:50%;background:#2563EB;flex:none;}
.ai-lp-chat-bubble {max-width:75%;padding:9px 11px;border-radius:9px;background:#EFF6FF;color:#334155;font-size:11px;line-height:1.45;}
.ai-lp-chat-row.user .ai-lp-chat-bubble {background:#1E293B;color:white;}
.ai-lp-score {padding:34px;border:1px solid #D9E2F0;border-radius:18px;background:#F8FAFC;box-shadow:0 22px 55px rgba(15,23,42,.09);}
.ai-lp-score-top {display:flex;justify-content:space-between;align-items:center;padding-bottom:22px;border-bottom:1px solid #E2E8F0;}
.ai-lp-score-top h3 {margin:0;font-size:20px;color:#111827;}
.ai-lp-candidate {text-align:right;font-size:12px;color:#64748B;}
.ai-lp-candidate strong {display:block;color:#111827;font-size:13px;}
.ai-lp-score-summary {display:grid;grid-template-columns:220px 1fr;gap:26px;padding:26px 0;}
.ai-lp-score-ring {height:190px;display:grid;place-items:center;}
.ai-lp-ring {width:150px;height:150px;border-radius:50%;background:conic-gradient(#2563EB 306deg,#DBEAFE 0);display:grid;place-items:center;}
.ai-lp-ring-inner {width:116px;height:116px;border-radius:50%;background:white;display:grid;place-items:center;text-align:center;}
.ai-lp-ring-inner strong {display:block;font-size:34px;color:#2563EB;}
.ai-lp-ring-inner span {display:block;font-size:12px;color:#64748B;}
.ai-lp-panel-grid {display:grid;grid-template-columns:1.35fr 1fr .95fr;gap:14px;}
.ai-lp-report-panel {min-height:210px;padding:18px;border:1px solid #E2E8F0;border-radius:12px;background:white;}
.ai-lp-report-panel h4 {margin:0 0 14px;font-size:14px;color:#111827;}
.ai-lp-answer {padding:10px 0;border-bottom:1px solid #EEF2F7;}
.ai-lp-answer:last-child {border-bottom:none;}
.ai-lp-answer strong {display:block;font-size:12px;color:#334155;margin-bottom:5px;}
.ai-lp-status {font-size:10px;font-weight:800;color:#2563EB;}
.ai-lp-status.warn {color:#B45309;}
.ai-lp-answer p {margin:4px 0 0;font-size:11px;line-height:1.5;color:#64748B;}
.ai-lp-tags {display:flex;flex-wrap:wrap;gap:7px;}
.ai-lp-tags span {padding:7px 9px;border-radius:7px;background:#EFF6FF;border:1px solid #DBEAFE;color:#2563EB;font-size:11px;font-weight:700;}
.ai-lp-panel-note {margin-top:14px;font-size:11px;line-height:1.55;color:#64748B;}
.ai-lp-project {min-height:82px;margin:8px 0 12px;border-radius:9px;padding:12px;background:#EFF6FF;border:1px solid #DBEAFE;}
.ai-lp-project strong {display:block;font-size:12px;color:#1E293B;}
.ai-lp-project span {display:block;margin-top:5px;font-size:11px;line-height:1.5;color:#64748B;}
.ai-lp-project-label {display:inline-block;padding:5px 7px;border-radius:6px;background:#2563EB;color:white;font-size:9px;font-weight:800;}
.ai-lp-feature-grid {display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}
.ai-lp-feature-grid .ai-lp-card {min-height:180px;}
.ai-lp-audience {display:grid;grid-template-columns:repeat(3,1fr);gap:16px;}
.ai-lp-audience-card {padding:24px;border:1px solid #E2E8F0;border-radius:14px;text-align:center;}
.ai-lp-audience-card .ai-lp-card-icon {margin:0 auto 14px;}
.ai-lp-audience-card p {font-size:14px;line-height:1.6;color:#64748B;margin:0;}
.ai-lp-final {margin:72px 0 40px;padding:58px 28px;border-radius:18px;text-align:center;
  background:linear-gradient(135deg,#EFF6FF 0%,#FFFFFF 55%,#DBEAFE 100%);border:1px solid #DBEAFE;}
.ai-lp-final h2 {max-width:760px;margin:0 auto 12px;font-size:42px;line-height:1.12;color:#0F172A;}
.ai-lp-final p {margin:0 0 24px;color:#64748B;font-size:16px;}
.ai-lp-final-secondary {display:block;margin-top:14px;color:#64748B;font-size:12px;}
.ai-lp-footer {border-top:1px solid #E2E8F0;padding:30px 0 8px;}
.ai-lp-footer-top {display:flex;justify-content:space-between;align-items:flex-start;gap:30px;}
.ai-lp-footer-desc {max-width:400px;margin:10px 0 0;color:#64748B;font-size:13px;line-height:1.6;}
.ai-lp-footer-links {display:flex;gap:22px;padding-top:10px;}
.ai-lp-footer-links a {font-size:13px;font-weight:600;color:#64748B;}
.ai-lp-footer-bottom {margin-top:26px;padding-top:18px;border-top:1px solid #EEF2F7;color:#94A3B8;font-size:12px;}
.ai-lp-footnote {margin-top:16px;text-align:center;font-size:11px;color:#94A3B8;}
@media (max-width:900px) {
  .ai-lp-links {display:none;}
  .ai-lp-hero {grid-template-columns:1fr;gap:46px;padding-top:58px;}
  .ai-lp h1 {font-size:48px;}
  .ai-lp-value-strip,.ai-lp-card-grid,.ai-lp-audience {grid-template-columns:repeat(2,1fr);}
  .ai-lp-value:nth-child(2) {border-right:none;}
  .ai-lp-value {border-bottom:1px solid #E2E8F0;}
  .ai-lp-steps {grid-template-columns:repeat(2,1fr);}
  .ai-lp-score-summary {grid-template-columns:180px 1fr;}
  .ai-lp-panel-grid {grid-template-columns:1fr 1fr;}
  .ai-lp-panel-grid .ai-lp-report-panel:first-child {grid-column:1/-1;}
  .ai-lp-feature-grid {grid-template-columns:repeat(2,1fr);}
}
@media (max-width:620px) {
  .block-container {padding:0 16px 30px!important;}
  .ai-lp-nav-inner {padding:0 16px;}
  .ai-lp-nav .ai-lp-btn {height:40px;padding:0 12px;font-size:12px;}
  .ai-lp-hero {padding:44px 0 54px;}
  .ai-lp h1 {font-size:38px;}
  .ai-lp-lead {font-size:16px;}
  .ai-lp-actions {flex-direction:column;align-items:stretch;}
  .ai-lp-actions .ai-lp-btn {width:100%;}
  .ai-lp-interview {grid-template-columns:1fr 1fr;gap:7px;padding:9px 9px 7px;min-height:178px;}
  .ai-lp-video-tile {height:160px;}
  .ai-lp-ai-headset {top:38px;transform:scale(.8);}
  .ai-lp-candidate-head {top:42px;transform:scale(.85);}
  .ai-lp-candidate-body {width:120px;height:100px;bottom:-45px;}
  .ai-lp-conversation {padding:20px 14px;}
  .ai-lp-question {font-size:14px;}
  .ai-lp-score-float {right:8px;bottom:-38px;}
  .ai-lp-value-strip,.ai-lp-card-grid,.ai-lp-modes,.ai-lp-steps,.ai-lp-audience,
  .ai-lp-feature-grid,.ai-lp-panel-grid {grid-template-columns:1fr;}
  .ai-lp-value {border-right:none;border-bottom:1px solid #E2E8F0;}
  .ai-lp-section {padding:60px 0;}
  .ai-lp-section h2 {font-size:32px;}
  .ai-lp-feature-list {grid-template-columns:1fr;}
  .ai-lp-score-summary {grid-template-columns:1fr;}
  .ai-lp-score-ring {height:170px;}
  .ai-lp-panel-grid .ai-lp-report-panel:first-child {grid-column:auto;}
  .ai-lp-footer-top {flex-direction:column;}
  .ai-lp-footer-links {flex-wrap:wrap;}
  .ai-lp-final h2 {font-size:34px;}
}
</style>
"""


# Render the sticky navigation and dashboard entry links.
def landing_nav():
    logo_icon = landing_icon("chat")
    return f"""
<nav class="ai-lp-nav">
  <div class="ai-lp-nav-inner">
    <a class="ai-lp-logo" href="#home"><span class="ai-lp-logo-mark">{logo_icon}</span>AI Interviewer</a>
    <div class="ai-lp-links">
      <a href="#home">Home</a>
      <a href="#how-it-works">How It Works</a>
      <a href="#features">Features</a>
      <a href="#why">Why AI Interviewer</a>
    </div>
    <div class="ai-lp-nav-actions">
      <a class="ai-lp-login" href="?mode=login">Log in</a>
      <a class="ai-lp-btn" href="?mode=demo">Try Demo →</a>
    </div>
  </div>
</nav>
"""


# Render the primary landing hero and realistic product preview.
def landing_hero():
    mic_icon = landing_icon("mic")
    return f"""
<section class="ai-lp-hero" id="home">
  <div>
    <div class="ai-lp-eyebrow">AI-POWERED INTERVIEW PRACTICE</div>
    <h1>Your Next Interview.<br><span>Best Performance.</span></h1>
    <p class="ai-lp-lead">Practice smarter with a personalized AI interviewer. Upload your resume, choose your interview style, and get actionable feedback to become interview-ready.</p>
    <div class="ai-lp-actions">
      <a class="ai-lp-btn" href="?mode=signup">Create Your Account →</a>
      <a class="ai-lp-btn ai-lp-btn-secondary" href="?mode=demo">Try Demo</a>
      <a class="ai-lp-btn ai-lp-btn-secondary" href="#how-it-works">Explore How It Works ↓</a>
    </div>
    <div class="ai-lp-trust">5-Minute Interviews &nbsp;•&nbsp; Resume-Based Questions &nbsp;•&nbsp; Instant Feedback</div>
  </div>
  <div class="ai-lp-preview">
    <div class="ai-lp-window">
      <div class="ai-lp-window-top">
        <span class="ai-lp-dot"></span><span class="ai-lp-dot"></span><span class="ai-lp-dot"></span>
        <span class="ai-lp-window-status">Interview in Progress</span>
      </div>
      <div class="ai-lp-interview">
        <div class="ai-lp-video-tile ai-lp-ai-tile">
          <div class="ai-lp-ai-headset"></div>
          <span class="ai-lp-tile-label">AI Interviewer</span>
        </div>
        <div class="ai-lp-video-tile ai-lp-candidate-tile">
          <div class="ai-lp-candidate-head"></div>
          <div class="ai-lp-candidate-body"></div>
          <span class="ai-lp-tile-label">Candidate</span>
        </div>
      </div>
      <div class="ai-lp-conversation">
        <div class="ai-lp-live-label">QUESTION 2 OF 3</div>
        <div class="ai-lp-question">Tell me about a challenging project you've worked on.</div>
      </div>
    </div>
    <div class="ai-lp-score-float"><small>Interview Score</small><strong>85 / 100</strong></div>
  </div>
</section>
"""


# Render the compact value strip below the hero.
def landing_values():
    items = [
        ("file", "Resume-Aware Questions"),
        ("spark", "AI-Powered Evaluation"),
        ("video", "Video & Text Interviews"),
        ("target", "Personalized Growth Plan"),
    ]
    cards = "".join(
        f'<div class="ai-lp-value">{landing_icon(icon)}<span>{label}</span></div>'
        for icon, label in items
    )
    return f'<div class="ai-lp-value-strip">{cards}</div>'


# Render the problem, solution and editorial argument.
def landing_problem():
    cards = [
        ("chat", "Generic Preparation", "Most practice questions don't reflect your resume, projects, or the role you're targeting."),
        ("chart", "No Meaningful Feedback", "You finish practising but still don't know what you answered well or where you went wrong."),
        ("target", "Unclear Next Steps", "Knowing what skills to learn and which projects to build can be as difficult as preparing for the interview."),
    ]
    card_html = "".join(
        f'<article class="ai-lp-card"><div class="ai-lp-card-icon">{landing_icon(icon)}</div>'
        f"<h3>{title}</h3><p>{text}</p></article>"
        for icon, title, text in cards
    )
    return f"""
<section class="ai-lp-section" id="why">
  <div class="ai-lp-section-head">
    <h2>Preparing for Interviews Shouldn't Feel Like Guesswork.</h2>
    <p>Reading interview questions is easy. Knowing how to answer them confidently is a different challenge.</p>
  </div>
  <div class="ai-lp-card-grid">{card_html}</div>
  <div class="ai-lp-solution">AI Interviewer brings your preparation, practice, and improvement into one focused experience.</div>
</section>
"""


# Render the four-step interview process.
def landing_how():
    steps = [
        ("user", "01", "BUILD YOUR PROFILE", "Enter your name and the job role you're preparing for."),
        ("file", "02", "UPLOAD YOUR RESUME", "Let AI understand your skills, projects, education, and experience."),
        ("video", "03", "TAKE YOUR INTERVIEW", "Choose a text or video interview and answer personalized questions."),
        ("chart", "04", "GET YOUR SCORECARD", "Review your performance and discover what to improve next."),
    ]
    step_html = "".join(
        f'<article class="ai-lp-step"><div class="ai-lp-step-top"><span class="ai-lp-step-num">STEP {number}</span>'
        f'<span class="ai-lp-step-icon">{landing_icon(icon)}</span></div><h3>{title}</h3><p>{text}</p></article>'
        for icon, number, title, text in steps
    )
    return f"""
<section class="ai-lp-section" id="how-it-works">
  <div class="ai-lp-section-head">
    <h2>From Resume to Interview-Ready in 5 Minutes.</h2>
    <p>Four simple steps. One personalized interview experience.</p>
  </div>
  <div class="ai-lp-steps">{step_html}</div>
</section>
"""


# Render the two product interview modes.
def landing_modes():
    check = landing_icon("check")
    video_points = "".join(
        f"<li>{check} {point}</li>" for point in [
            "AI avatar interviewer",
            "Voice-based interaction",
            "Realistic interview experience",
            "Resume-aware questions",
        ]
    )
    text_points = "".join(
        f"<li>{check} {point}</li>" for point in [
            "Interactive AI chatbot",
            "One question at a time",
            "Personalized questions",
            "Detailed answer evaluation",
        ]
    )
    return f"""
<section class="ai-lp-section">
  <div class="ai-lp-section-head">
    <h2>Practice Your Way.</h2>
    <p>Choose the interview experience that works best for you.</p>
  </div>
  <div class="ai-lp-modes">
    <article class="ai-lp-mode">
      <div class="ai-lp-mode-visual"><div class="ai-lp-video-ui">
        <div class="ai-lp-video-main"><div class="ai-lp-video-person"></div></div>
        <div class="ai-lp-video-side"><span></span><span></span><span></span></div>
      </div></div>
      <div class="ai-lp-mode-body">
        <h3>Face Your AI Interviewer</h3>
        <p>Experience a more realistic interview with an AI-powered video avatar. Practise answering questions just like you would in a real interview.</p>
        <ul class="ai-lp-feature-list">{video_points}</ul>
        <a class="ai-lp-btn" href="?mode=login">Try Video Interview →</a>
      </div>
    </article>
    <article class="ai-lp-mode">
      <div class="ai-lp-mode-visual"><div class="ai-lp-chat-ui">
        <div class="ai-lp-chat-row"><span class="ai-lp-chat-dot"></span><div class="ai-lp-chat-bubble">Explain one project from your resume.</div></div>
        <div class="ai-lp-chat-row user"><div class="ai-lp-chat-bubble">I built a REST API using Python and FastAPI.</div></div>
        <div class="ai-lp-chat-row"><span class="ai-lp-chat-dot"></span><div class="ai-lp-chat-bubble">What problem did the project solve?</div></div>
      </div></div>
      <div class="ai-lp-mode-body">
        <h3>Think. Type. Improve.</h3>
        <p>Prefer typing your answers? Practise through an interactive AI chat interview with personalized questions and structured feedback.</p>
        <ul class="ai-lp-feature-list">{text_points}</ul>
        <a class="ai-lp-btn ai-lp-btn-secondary" href="?mode=login">Try Text Interview →</a>
      </div>
    </article>
  </div>
</section>
"""


# Render an illustrative scorecard report preview.
def landing_scorecard():
    return """
<section class="ai-lp-section">
  <div class="ai-lp-section-head">
    <h2>Don't Just Finish an Interview. Know What to Do Next.</h2>
    <p>Your interview doesn't end with a score. It ends with a clear plan to get better.</p>
  </div>
  <div class="ai-lp-score">
    <div class="ai-lp-score-top">
      <h3>Interview Performance Report</h3>
      <div class="ai-lp-candidate">Candidate<strong>Alex Morgan</strong>Role: Python Developer</div>
    </div>
    <div class="ai-lp-score-summary">
      <div class="ai-lp-score-ring"><div class="ai-lp-ring"><div class="ai-lp-ring-inner"><div><strong>85</strong><span>out of 100</span></div></div></div></div>
      <div class="ai-lp-panel-grid">
        <div class="ai-lp-report-panel">
          <h4>Answer-by-Answer Feedback</h4>
          <div class="ai-lp-answer">
            <strong>What is the difference between a list and a tuple in Python?</strong>
            <span class="ai-lp-status">Strong Answer</span>
            <p>Good understanding of mutability and practical differences. Could improve by mentioning performance and use cases.</p>
          </div>
          <div class="ai-lp-answer">
            <strong>Explain how REST APIs work.</strong>
            <span class="ai-lp-status warn">Needs Improvement</span>
            <p>The basic concept is correct, but the answer needs more detail about HTTP methods, status codes, and stateless communication.</p>
          </div>
        </div>
        <div class="ai-lp-report-panel">
          <h4>Skills to Strengthen</h4>
          <div class="ai-lp-tags"><span>FastAPI</span><span>SQL Optimization</span><span>Unit Testing</span><span>Docker</span></div>
          <p class="ai-lp-panel-note">Identify skills that could strengthen your profile for the role you're targeting.</p>
        </div>
        <div class="ai-lp-report-panel">
          <h4>Your Recommended Next Project</h4>
          <div class="ai-lp-project"><strong>Build a Production-Ready REST API</strong><span>Create a Python FastAPI application with authentication, PostgreSQL, API validation, and automated testing.</span></div>
          <span class="ai-lp-project-label">Recommended Next Step</span>
        </div>
      </div>
    </div>
  </div>
  <p class="ai-lp-footnote">Illustrative sample data — your actual scorecard will be personalized to your interview.</p>
</section>
"""


# Render the six core feature cards.
def landing_features():
    features = [
        ("file", "RESUME-AWARE INTERVIEWS", "Questions are tailored to your resume, skills, projects, and target job role."),
        ("spark", "INTELLIGENT QUESTION GENERATION", "AI generates relevant questions to make each practice session more meaningful."),
        ("chat", "INTERACTIVE AI INTERVIEWER", "Have a natural interview experience with an AI chatbot or video avatar."),
        ("chart", "ANSWER-LEVEL FEEDBACK", "Understand what you did well and exactly where your answers need improvement."),
        ("target", "SKILL GAP ANALYSIS", "Discover the skills missing from your profile based on your target role."),
        ("user", "PERSONALIZED PROJECT RECOMMENDATION", "Get one practical project recommendation to strengthen your portfolio."),
    ]
    cards = "".join(
        f'<article class="ai-lp-card"><div class="ai-lp-card-icon">{landing_icon(icon)}</div>'
        f"<h3>{title}</h3><p>{text}</p></article>"
        for icon, title, text in features
    )
    return f"""
<section class="ai-lp-section" id="features">
  <div class="ai-lp-section-head">
    <h2>Everything You Need to Prepare Better.</h2>
  </div>
  <div class="ai-lp-feature-grid">{cards}</div>
</section>
"""


# Render the audience segment cards.
def landing_audience():
    cards = [
        ("user", "Students preparing for campus placements."),
        ("spark", "Fresh graduates preparing for their first job."),
        ("target", "Job seekers improving their interview performance."),
    ]
    card_html = "".join(
        f'<article class="ai-lp-audience-card"><div class="ai-lp-card-icon">{landing_icon(icon)}</div>'
        f"<p>{text}</p></article>"
        for icon, text in cards
    )
    return f"""
<section class="ai-lp-section">
  <div class="ai-lp-section-head">
    <h2>Built for Your Next Career Move.</h2>
  </div>
  <div class="ai-lp-audience">{card_html}</div>
</section>
"""


# Render the closing call to action.
def landing_final_cta():
    return """
<section class="ai-lp-final">
  <h2>Your Next Opportunity Deserves Your Best Preparation.</h2>
  <p>Stop wondering how you would perform in an interview. Experience it, learn from it, and improve.</p>
  <a class="ai-lp-btn" href="?mode=login">Start Your First Interview →</a>
  <a class="ai-lp-btn ai-lp-btn-secondary" href="?mode=demo">Try Demo</a>
  <span class="ai-lp-final-secondary">No complicated setup. Just your resume, your target role, and five minutes.</span>
</section>
"""


# Render the minimal professional footer.
def landing_footer():
    logo_icon = landing_icon("chat")
    return f"""
<footer class="ai-lp-footer">
  <div class="ai-lp-footer-top">
    <div>
      <div class="ai-lp-logo"><span class="ai-lp-logo-mark">{logo_icon}</span>AI Interviewer</div>
      <p class="ai-lp-footer-desc">Practice smarter. Understand your strengths. Prepare for what's next.</p>
    </div>
    <div class="ai-lp-footer-links">
      <a href="#home">Home</a>
      <a href="#how-it-works">How It Works</a>
      <a href="#features">Features</a>
      <a href="?mode=login">Log in</a>
      <a href="?mode=demo">Try Demo</a>
    </div>
  </div>
  <div class="ai-lp-footer-bottom">© 2026 AI Interviewer. Built to help candidates grow.</div>
</footer>
"""


# Compose every landing section and render the complete marketing page.
def show_landing_page():
    html = (
        landing_nav()
        + landing_hero()
        + landing_values()
        + landing_problem()
        + landing_how()
        + landing_modes()
        + landing_scorecard()
        + landing_features()
        + landing_audience()
        + landing_final_cta()
        + landing_footer()
    )
    st.markdown(landing_css(), unsafe_allow_html=True)
    st.markdown(f'<main class="ai-lp">{html}</main>', unsafe_allow_html=True)




