import os
from dotenv import load_dotenv
load_dotenv()

# ===== App/UI =====
APP_TITLE = os.getenv("APP_TITLE", "📧 MailMind — Gmail AI Assistant")

# ===== AI Provider / Models =====
AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
MAX_OUTPUT_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS", "512"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.2"))

# ===== Gmail / OAuth Scopes =====
SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose",
    "https://www.googleapis.com/auth/gmail.modify",
]

# ===== Prioritizer keywords =====
IMPORTANT_KEYWORDS = [
    "urgent", "asap", "important", "deadline",
    "action required", "request", "follow up", "invoice"
]
PROMO_KEYWORDS = [
    "unsubscribe", "sale", "offer", "promotion",
    "newsletter", "deal"
]

# ===== Promotional filtering configuration =====
PROMO_SENDER_HINTS = [
    "no-reply", "noreply", "newsletter", "marketing", "offers", "promo" , "naukri"
]