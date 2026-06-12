# 🔍 Beware
This is a lightweight web service to analyze text or HTML for phishing indicators. It extracts URLs and domains, checks links against Google Safe Browsing, performs DNS reputation checks, and analyzes text with Google GenAI to identify social-engineering tactics and risk levels.

Built using:

- 🐍 Python
- ⚡ FastAPI
- 🌐 Static frontend (HTML/CSS/JS)

---

## 🚀 Features

- Check URLs against Google Safe Browsing
- DNS reputation checks via Cloudflare DNS JSON API
- NLP-based phishing analysis using Google GenAI (Gemini)

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <repo-url>
cd Beware
```

### 2. Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configuration

Create a `.env` file in the project root or set environment variables in your shell. Example `.env`:

```env
API_KEY_GOOGLE_SAFE_BROWSING=your_google_safe_browsing_key
GOOGLE_APPLICATION_CREDENTIALS=your_google_application_credentials_key
```

- `API_KEY_GOOGLE_SAFE_BROWSING`: required for Google Safe Browsing checks.
- Google GenAI credentials: follow `google-genai` SDK setup (application-default credentials or service account).

### 5. Run the app

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then open your browser at `http://127.0.0.1:8000`.

---
