# LeadFlow AI

**A lightweight customer-support automation dashboard built with Python and FastAPI.**

LeadFlow AI is a portfolio prototype that demonstrates how a small business can capture customer questions, provide instant knowledge-base replies, store conversations, and flag uncertain requests for human review.

> **Current scope:** This first release uses a deterministic, rule-based assistant. It does not call an LLM or connect to WhatsApp/Instagram. Those integrations are future extensions, not current features.

## Features

- Customer support dashboard
- Customer name and optional email capture
- Knowledge-base replies for pricing, shipping, and returns
- Human escalation for explicit requests and unknown questions
- SQLite conversation storage
- JSON API for conversation records
- Health-check endpoint
- Automated unit tests
- Responsive interface

## Tech stack

- Python 3.10+
- FastAPI
- SQLite
- Jinja2
- HTML and CSS
- Pytest

## Run locally

### 1. Create and activate a virtual environment

**Windows (Command Prompt):**
```bat
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies
```bash
python -m pip install -r requirements.txt
```

### 3. Start the app
```bash
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 in your browser.

## API

- `GET /health` — service health
- `GET /api/conversations` — latest saved conversations
- `POST /chat` — submit a customer message (form fields: `customer_name`, `customer_email`, `message`)

Interactive API docs are available at http://127.0.0.1:8000/docs.

## Run tests
```bash
python -m pytest -q
```

## Project structure

```text
leadflow-ai/
├── app/
│   ├── assistant.py
│   ├── database.py
│   ├── main.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       └── style.css
├── tests/
│   └── test_assistant.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Important limitations

This is an educational portfolio prototype, not a production customer-support platform. It has no authentication, role-based access, rate limiting, encryption-at-rest, external messaging integration, or live order-system integration. Do not expose it publicly or enter real customer personal data.

## Roadmap

- [ ] Editable knowledge base
- [ ] Admin authentication and authorization
- [ ] Conversation detail view and status management
- [ ] LLM provider interface with a local/free option where feasible
- [ ] Webhook integrations
- [ ] Docker deployment and CI workflow
- [ ] More integration and API tests

## License

MIT
