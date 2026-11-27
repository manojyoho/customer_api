# Customer API

A FastAPI CRUD API backed by SQLAlchemy and PostgreSQL.

## Setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
```

Set `DATABASE_URL` in `.env` to the PostgreSQL connection URL for your database.

## Database

Apply the migrations:

```powershell
alembic upgrade head
```

## Run

```powershell
uvicorn customer_api.main:app --reload
```

The health endpoint is `GET /health`. Customer endpoints are `GET /customers`,
`POST /customers`, `GET /customers/{customer_id}`,
`PATCH /customers/{customer_id}`, and `DELETE /customers/{customer_id}`.
Interactive API documentation is available at `/docs`.

## Test

```powershell
python -m pytest
```
