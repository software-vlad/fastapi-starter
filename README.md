# FastAPI Starter

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688.svg)](https://fastapi.tiangolo.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-dc5a21.svg)](https://www.sqlalchemy.org/)
[![Alembic](https://img.shields.io/badge/Alembic-1.14-3e5e88.svg)](https://alembic.sqlalchemy.org/)
[![pytest](https://img.shields.io/badge/tested%20with-pytest-8ca9f7.svg)](https://docs.pytest.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Professional, production-ready FastAPI API starter with JWT authentication, SQLAlchemy ORM, Alembic migrations, CORS, per-IP rate limiting, and a health endpoint.

**One-line pitch:** Batteries-included FastAPI starter template so you can ship secure, typed, migration-managed APIs on day one.

---

## Features

| Feature | Description |
|---|---|
| **JWT Auth** | HS256 bearer-token auth via PyJWT, pydantic-settings config |
| **SQLAlchemy 2.0** | Async-ready ORM models (User, Item) with declarative base |
| **Alembic** | Schema migrations versioned under `alembic/versions` |
| **CORS** | Configurable allowed origins via settings |
| **Rate limiting** | Fixed-window, per-client-IP middleware (`RateLimitMiddleware`) |
| **Health check** | `GET /health` returning `{status, version}` |
| **Pydantic v2** | Request/response schemas with validation |
| **Tests** | pytest + TestClient suite under `tests/` |

---

## Quick Start

```bash
# 1. Clone & enter
git clone <repo> fastapi-starter
cd fastapi-starter

# 2. Create & activate a virtualenv
python3 -m venv .venv
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# edit .env — set secret_key and database_url before running

# 5. Run the database migrations
alembic upgrade head

# 6. Start the server
uvicorn main:app --reload

# 7. Verify
curl -i http://127.0.0.1:8000/health
# HTTP/1.1 200 OK
# {"status":"ok","version":"0.1.0"}
```

The API is then available at `http://127.0.0.1:8000` with interactive docs at `/docs` and `/openapi.json`.

---

## Environment (`.env.example`)

Copy `.env.example` to `.env` and adjust values for your environment:

```
# --- App ---
app_name=FastAPI Starter
app_version=0.1.0
debug=false

# --- Security (REPLACE BEFORE DEPLOYMENT) ---
secret_key=change-me-to-a-long-random-string
algorithm=HS256
access_token_expire_minutes=10080

# --- Database ---
database_url=sqlite:///./fastapi.db

# --- CORS (comma separated) ---
cors_origins=http://localhost:3000,http://localhost:8000

# --- Rate limiting ---
rate_limit_requests=100
rate_limit_window_seconds=60

# --- Schema ---
auto_create_tables=true
```

> **Security:** `secret_key` must be replaced with a long random string before any deployment. Never commit `.env`.

---

## API Reference

### Health

| Method | Endpoint | Response | Description |
|---|---|---|---|
| `GET` | `/health` | `200 {status, version}` | Service health check |

### Authentication (`/api/auth`)

| Method | Endpoint | Response | Description |
|---|---|---|---|
| `POST` | `/login` | `200 {access_token, token_type}` | Obtain a JWT bearer token |
| `POST` | `/register` | `201 {user}` | Register a new user |

### CRUD (`/api`)

| Method | Endpoint | Response | Description |
|---|---|---|---|
| `GET` | `/items` | `200 [item, …]` | List items |
| `POST` | `/items` | `201 item` | Create an item |
| `GET` | `/items/{id}` | `200 item` / `404` | Get one item |
| `PUT` | `/items/{id}` | `200 item` / `404` | Update an item |
| `DELETE` | `/items/{id}` | `204` / `404` | Delete an item |

> Authenticated endpoints require `Authorization: Bearer <token>` header.

---

## Testing

Run the suite with pytest:

```bash
source .venv/bin/activate
python -m pytest
```

Example test (`tests/test_health.py`):

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_returns_ok() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
```

### Manual curl examples

```bash
# Health check
curl -i http://127.0.0.1:8000/health

# Register a user
curl -X POST http://127.0.0.1:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"alice@example.com","password":"secret123"}'

# Log in and capture the token
TOKEN=$(curl -s -X POST http://127.0.0.1:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"alice@example.com","password":"secret123"}' | jq -r .access_token)

# Call a protected CRUD endpoint
curl -i http://127.0.0.1:8000/api/items \
  -H "Authorization: Bearer $TOKEN"
```

---

## Project Layout

```
fastapi-starter/
├── alembic/              # Alembic migration env + versions
├── app/
│   ├── core/             # config, security, dependencies, rate_limit
│   ├── db/               # session, crud
│   ├── models/           # user, item (SQLAlchemy)
│   ├── routers/          # auth, crud, health
│   └── schemas/          # user, token, item, health (pydantic)
├── tests/
│   └── test_health.py
├── main.py               # create_app factory + `app = create_app()`
├── alembic.ini
├── requirements.txt
├── .env.example          # copy to .env and customize
└── README.md
```

---

## Keywords

fastapi, python, api, starter, template, jwt, authentication, sqlalchemy, alembic, migrations, cors, rate-limiting, pydantic, health-check, rest
