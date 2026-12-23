# FastAPI Starter

A production-ready FastAPI starter template with JWT authentication, CRUD, Alembic migrations, CORS, and rate limiting. Runs with `uvicorn main:app`.

## Features

- **App factory** — `create_app()` in `main.py`
- **JWT auth** — register (`/api/auth/register`), login (`/api/auth/login`), me (`/api/auth/me`)
- **User model** — SQLAlchemy with scrypt password hashing
- **CRUD router** — paginated items protected by JWT
- **Alembic** — migrations under `alembic/` (`alembic upgrade head`)
- **CORS** — configurable via settings
- **Rate limiting** — fixed-window per client IP
- **Health check** — `/health`
- **Settings** — pydantic-settings, `.env` driven

## Quick start

```bash
# 1. Create and activate a venv
python3 -m venv .venv
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure
cp .env.example .env
# Edit .env (set SECRET_KEY before deploying)

# 4. Run migrations (optional; tables auto-create on startup)
alembic upgrade head

# 5. Run
uvicorn main:app
```

Server at `http://127.0.0.1:8000`; docs at `/docs`.

## Endpoints

| Method | Path | Auth | Notes |
|--------|------|------|-------|
| GET | /health | no | Health check |
| POST | /api/auth/register | no | Create user, returns User |
| POST | /api/auth/login | no | Returns JWT access token |
| GET | /api/auth/me | Bearer | Current user |
| GET | /api/items | Bearer | List own items |
| POST | /api/items | Bearer | Create item |
| GET | /api/items/{id} | Bearer | Read item |
| PUT | /api/items/{id} | Bearer | Update item |
| DELETE | /api/items/{id} | Bearer | Delete item |

## Project layout

```
fastapi-starter/
├── main.py              # app factory + `app = create_app()`
├── alembic.ini          # Alembic config
├── alembic/             # migrations
│   └── versions/0001_initial.py
├── app/
│   ├── core/
│   │   ├── config.py    # pydantic-settings
│   │   ├── dependencies.py  # get_db, get_current_active_user
│   │   ├── rate_limit.py    # fixed-window rate limiter
│   │   └── security.py    # scrypt hashing + PyJWT
│   ├── crud/db/         # DB session + CRUD operations
│   ├── models/          # SQLAlchemy User, Item
│   ├── routers/         # auth, crud, health
│   └── schemas/         # Pydantic request/response schemas
├── .env.example
├── .gitignore
└── requirements.txt
```

## License

MIT.