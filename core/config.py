import os
from dotenv import load_dotenv
load_dotenv()


LANGCHAIN_TRACING_V2 = os.getenv("LANGCHAIN_TRACING_V2", "true")
LANGCHAIN_API_KEY = os.getenv("LANGCHAIN_API_KEY", "")
LANGCHAIN_PROJECT = os.getenv("LANGCHAIN_PROJECT", "MailMind-Dev")

if LANGCHAIN_TRACING_V2.lower() == "true" and LANGCHAIN_API_KEY:
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_API_KEY"] = LANGCHAIN_API_KEY
    os.environ["LANGCHAIN_PROJECT"] = LANGCHAIN_PROJECT

APP_TITLE = os.getenv("APP_TITLE", "📧 MailMind — Gmail AI Assistant")

TIMEZONE = os.getenv("TIMEZONE", "Asia/Kolkata")  

GMAIL_BATCH_SIZE = int(os.getenv("GMAIL_BATCH_SIZE", "50"))  
GMAIL_LIST_FIELDS = "messages(id,threadId),nextPageToken"
GMAIL_GET_FIELDS = "id,threadId,internalDate,snippet,payload/headers"

AI_PROVIDER = os.getenv("AI_PROVIDER", "gemini")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
MAX_OUTPUT_TOKENS = int(os.getenv("MAX_OUTPUT_TOKENS", "512"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.2"))

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly",
    "https://www.googleapis.com/auth/gmail.compose",
    "https://www.googleapis.com/auth/gmail.modify",
]

IMPORTANT_KEYWORDS = [
    "urgent", "asap", "important", "deadline",
    "action required", "request", "follow up", "invoice",

    "meeting", "schedule", "reschedule", "appointment",
    "minutes of meeting", "MoM", "task", "update", "reminder",

    "exam", "results", "assignment", "submission", "project", "lab",

    "bill", "payment", "receipt", "transaction",
    "bank", "statement", "salary", "scholarship", "refund",

    "otp", "password reset", "security alert",
    "verification", "confirm", "confirmation",

    "offer letter", "joining", "interview", "shortlisted",
    "selected", "recruitment", "placement", "application"
]

PROMO_KEYWORDS = [
    "unsubscribe", "sale", "offer", "promotion",
    "newsletter", "deal",

    "discount", "coupon", "limited time", "exclusive",
    "flash sale", "shop now", "buy 1 get 1", "clearance",

    "subscribe", "subscription", "ad", "advertisement",
    "campaign", "special price", "voucher", "bonus",

    "movie tickets", "concert", "event", "lottery",
    "spin & win", "gaming", "win big", "cashback"
]

PROMO_SENDER_HINTS = [
    "no-reply", "noreply", "newsletter", "marketing", "offers", "promo",

    "mailer", "campaign", "ads", "deals", "sales", "support@", "info@", "mail@timesjobs.com",

    "amazon", "flipkart", "myntra", "ajio", "snapdeal", "ebay",

    "makemytrip", "yatra", "goibibo", "booking.com", "airlines",

    "spotify", "netflix", "hotstar", "zomato", "swiggy", "bookmyshow",

    "hello.strat@e.nymag.com", "LinkedIn", "MSN", "foundit"
]
