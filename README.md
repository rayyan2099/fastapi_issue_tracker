# Issue Tracker API

A simple issue-tracking API built with FastAPI. Issues are stored in `data/issues.json`.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API documentation is available at `/docs`.

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/health` | Check that the app is running |
| `GET` | `/api/v1/issues/` | List issues |
| `POST` | `/api/v1/issues/` | Create an issue |
| `GET` | `/api/v1/issues/{issue_id}` | Get an issue |
| `PUT` | `/api/v1/issues/{issue_id}` | Update an issue |

Issues have a title, description, priority (`low`, `medium`, or `high`), and status (`open`, `in_progress`, or `close`).

Example request to create an issue:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/issues/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Fix login bug",
    "description": "Users cannot sign in with valid credentials.",
    "priority": "high",
    "status": "open"
  }'
```
