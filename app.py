import streamlit as st
import os
from core.logger import setup_logger
logger = setup_logger(__name__)
from core.config import APP_TITLE
from services.mail_client import MailClient
from services.prioritizer import score_email, is_promotional, filter_by_timeframe
from providers.ai_provider import AIProvider
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title=APP_TITLE, layout="wide")
st.title(APP_TITLE)

# ---------------------- SIDEBAR ----------------------
col1, col2, col3 = st.sidebar.columns([1, 3, 1])
with col2:
    st.image("assets/gmail_logo.jpg", width=100)

# ---- Filtering Controls ----
st.sidebar.markdown("### Filtering")
hide_promotions = st.sidebar.checkbox("Hide promotional emails", value=True, help="Filter newsletters/offers/promotions")
time_unit = st.sidebar.selectbox("Time-based Filtering", ["Off", "Hours", "Days"], index=2, help="Show only recent emails")
selected_hours = None
if time_unit == "Hours":
    selected_hours = st.sidebar.slider("Select hours", min_value=1, max_value=72, value=24, step=1)
elif time_unit == "Days":
    days = st.sidebar.slider("Select days", min_value=1, max_value=30, value=7, step=1)
    selected_hours = days * 24

st.sidebar.markdown("### Gmail OAuth Setup")
client_secret_upload = st.sidebar.file_uploader(
    "📎 Upload client_secret.json (OAuth 2.0 Desktop app)", type="json"
)
max_fetch = st.sidebar.number_input(
    "📩 Max emails to fetch", min_value=10, max_value=500, value=50, step=10
)
top_n = st.sidebar.slider("📌 Show top N emails", 1, 50, 10)

# ---------------------- INIT CLIENT ----------------------
emails = []
client = None
if client_secret_upload:
    # Always create a new client when user uploads a new JSON
    st.session_state.client = MailClient(client_secret_upload=client_secret_upload)

if "client" in st.session_state:
    client = st.session_state.client

# ---------------------- FETCH EMAILS ----------------------
if client:
    try:
        emails = client.fetch_emails(limit=int(max_fetch))
        try:
            profile = client._ensure_credentials().users().getProfile(userId="me").execute()
            st.sidebar.success(f"✅ Logged in as: {profile.get('emailAddress')}")
        except Exception:
            st.sidebar.warning("⚠️ Not logged in yet.")
    except Exception as e:
        st.error(f"❌ Error fetching emails: {e}")

# ---------------------- SCORING ----------------------
for e in emails:
    e["score"] = score_email(e)

emails_sorted = sorted(emails, key=lambda x: (x["score"], x.get("date")), reverse=True)
emails_display = emails_sorted[:top_n]

# ---------------------- CUSTOM STYLES ----------------------
st.markdown(
    """
<style>
    .stButton>button {
        border-radius: 20px;
        padding: 6px 16px;
        font-weight: 500;
        margin-top: 6px;
        margin-bottom: 6px;
    }
    .summarize-btn button {
        background-color: #34a853; color: white;
    }
    .summarize-btn button:hover {
        background-color: #2c8c47; color: white;
    }
    .draft-btn button {
        background-color: #fbbc05; color: black;
    }
    .draft-btn button:hover {
        background-color: #e0a800; color: black;
    }
    .send-btn button {
        background-color: #1a73e8; color: white;
    }
    .send-btn button:hover {
        background-color: #1558b0; color: white;
    }
</style>
""",
    unsafe_allow_html=True,
)

# ---------------------- DASHBOARD ----------------------
for e in emails_display:
    with st.expander(f"📩 {e.get('subject','(no subject)')} — Score: {e['score']}"):
        st.markdown(f"**From:** {e.get('from')}")
        st.markdown(f"**Date:** {e.get('date','-')}")
        st.markdown("**Snippet:**")
        st.write(e.get('snippet',''))

        # --- AI Summaries ---
        if "summaries" not in st.session_state:
            st.session_state["summaries"] = {}

        col1, col2, col3 = st.columns([1, 1, 1])

        with col1:
            if st.button("📝 Summarize", key=f"summ_{e['id']}"):
                provider = AIProvider()
                prompt = "Summarize the following email in 2-3 lines.\n\nSubject: " + (e.get('subject','')) + "\n\nBody: " + (e.get('snippet',''))
                summary = provider.generate(prompt, max_tokens=120)
                st.session_state["summaries"][e["id"]] = summary

        if e["id"] in st.session_state["summaries"]:
            st.markdown("**AI Summary:**")
            st.info(st.session_state["summaries"][e["id"]])

        # --- Draft Replies ---
        if "drafts" not in st.session_state:
            st.session_state["drafts"] = {}

        with col2:
            if st.button("✍️ Draft Reply", key=f"draft_{e['id']}"):
                provider = AIProvider()
                prompt = "Write a short professional reply.\n\nSubject: " + (e.get('subject','')) + "\n\nBody: " + (e.get('snippet','')) + "\n\nKeep it concise."
                draft = provider.generate(prompt)
                st.session_state["drafts"][e["id"]] = draft

        if e["id"] in st.session_state["drafts"]:
            draft_text = st.text_area(
                "✍️ Edit Draft",
                value=st.session_state["drafts"][e["id"]],
                height=150,
                key=f"draft_text_{e['id']}",
            )

            with col3:
                if st.button("📤 Send Reply", key=f"send_{e['id']}"):
                    try:
                        result = client.send_reply(
                            to_email=e["from"],
                            subject=e["subject"],
                            body_text=draft_text,
                            thread_id=e["threadId"],
                        )
                        st.success(f"✅ Reply sent! Gmail ID: {result['id']}")
                        del st.session_state["drafts"][e["id"]]
                    except Exception as send_err:
                        st.error(f"❌ Error sending reply: {send_err}")