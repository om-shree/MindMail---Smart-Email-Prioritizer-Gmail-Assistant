📧 MailMind — AI-Powered Gmail Assistant
🚀 Overview

MailMind is an AI-powered Gmail assistant that helps users prioritize, summarize, and reply to emails efficiently.
It integrates directly with the Gmail API and uses Google’s Gemini model (via LangChain) to provide intelligent insights.

With MailMind, users can:

Connect their Gmail securely via OAuth.

See prioritized inboxes with urgency scores.

Filter out promotional emails automatically.

Read full plaintext emails (HTML converted when needed).

Summarize long emails in seconds.

Draft professional replies with customizable tone.

Reply directly in Gmail threads from the app.

🏗️ Features
🔑 Gmail Integration

OAuth2 login via client_secret.json

Token persistence in token.json (auto-refresh when expired)

Fetch headers, snippets, and full body of emails

Send replies directly via Gmail API

📌 Smart Inbox Triage

Priority scoring (1–10) based on:

Urgency keywords (urgent, asap, meeting)

Recency (newer = higher score)

Promotional email detection (keywords + known promo senders: Flipkart, Myntra, Swiggy, etc.)

Time-window filters (last 24h, 7d, etc.)

🤖 AI-Powered Assistance (Gemini via LangChain)

Summarization: Short, concise 2–3 sentence summaries

Reply drafting: Suggests polite, professional replies

Tone control: e.g., formal, friendly, or brief

🖥️ Streamlit Web App

Login with Gmail

Browse prioritized inbox

Open and read full email text

Click Summarize → AI-generated summary

Click Draft Reply → AI-suggested response

Click Send Reply → sends via Gmail API

📊 Logging & Observability

Configurable logging (console + optional file logs)

LangSmith tracing enabled for LLM calls if LANGCHAIN_API_KEY is provided

📂 Project Structure
.
├── app.py                  # Streamlit app entry point
├── core/
│   ├── config.py           # Configuration (.env loader, constants, keywords)
│   ├── logger.py           # Centralized logging setup
├── services/
│   ├── mail_client.py      # Gmail API client (OAuth, fetch, send)
│   ├── prioritizer.py      # Email scoring, promo detection
├── providers/
│   ├── ai_provider.py      # Gemini LLM integration via LangChain
├── utils/
│   ├── attachment_parser.py# Placeholder for future attachment handling
├── assets/
│   └── gmail_logo.jpg      # Branding image
├── requirements.txt        # Python dependencies
├── .env.example            # Example environment config
└── README.md               # Project documentation

⚙️ Setup & Installation
1. Clone the repo
git clone https://github.com/your-username/mailmind.git
cd mailmind

2. Install dependencies
pip install -r requirements.txt

3. Create .env file

Copy .env.example → .env and fill in values:

# App
APP_TITLE=📧 MailMind — Gmail AI Assistant
TIMEZONE=Asia/Kolkata

# Gemini LLM
GEMINI_API_KEY=your_google_gemini_api_key
GEMINI_MODEL=gemini-pro
MAX_OUTPUT_TOKENS=512
TEMPERATURE=0.4

# Logging
LOG_LEVEL=INFO

# LangSmith (optional)
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_PROJECT=MailMind-Dev
LANGCHAIN_TRACING_V2=true

4. Add Gmail OAuth credentials

Go to Google Cloud Console

Enable Gmail API

Create OAuth 2.0 Client ID (Desktop App)

Download client_secret.json and place it in the project root

▶️ Running the App
streamlit run app.py


First run → browser opens Google OAuth login screen

Approve Gmail access → token.json will be saved

Inbox loads with prioritized emails

🖼️ Screenshots (optional section for client PPT)

Login Screen

Prioritized Inbox with Scores

Full Email View

AI Summary + Draft Reply

🔒 Security Notes

Credentials (token.json) are stored locally only.

For production:

Use encrypted secrets storage.

Restrict Gmail OAuth scopes to minimum required.

Consider deploying behind secure login.

Emails are processed locally; AI calls send email content to Gemini API — ensure compliance with data policies.

📈 Roadmap

 Attachment parsing (PDF, Docs, Images → text)

 Multi-account support

 Advanced filters (labels, categories)

 Rich-text/HTML replies

 OpenAI / Anthropic model support

🤝 Contributing

PRs are welcome! Please open issues for bugs or feature requests.