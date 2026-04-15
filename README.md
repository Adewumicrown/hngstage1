# Personal API

A minimal Flask API with three endpoints.

## Run locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Endpoints

| Endpoint | Response |
|----------|----------|
| GET / | `{"message": "API is running"}` |
| GET /health | `{"message": "healthy"}` |
| GET /me | `{"name": "...", "email": "...", "github": "..."}` |

## Live URL

http://your-ip-or-domain.com
