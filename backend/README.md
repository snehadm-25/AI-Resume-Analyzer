# Backend - AI Resume Analyzer

Run locally:

1. Create virtualenv and install:

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Copy `.env.example` to `.env` and fill values.
3. Start server:

```bash
flask run --host=0.0.0.0 --port=5000
```

Routes live under `/api/`.
