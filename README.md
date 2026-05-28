# FastAPI PostgreSQL CRUD

A clean, async FastAPI project with PostgreSQL for full CRUD operations.

## Project Structure

```
fastapi_pg_crud/
├── src/
│   ├── app/
│   │   ├── config.py        # Pydantic settings (reads from .env)
│   │   ├── database.py      # Async SQLAlchemy engine + session
│   │   └── main.py          # FastAPI app factory + lifespan
│   │
│   ├── api/
│   │   └── v1/
│   │       ├── router.py              # Aggregates all v1 routes
│   │       └── endpoints/
│   │           ├── users.py           # User CRUD endpoints
│   │           └── items.py           # Item CRUD endpoints
│   │
│   ├── models/
│   │   ├── user.py          # SQLAlchemy User ORM model
│   │   └── item.py          # SQLAlchemy Item ORM model
│   │
│   ├── schemas/
│   │   ├── user.py          # Pydantic User schemas (Create/Update/Response)
│   │   └── item.py          # Pydantic Item schemas
│   │
│   ├── crud/
│   │   ├── base.py          # Generic BaseCRUD (get, list, create, update, delete)
│   │   ├── user.py          # UserCRUD with email lookup
│   │   └── item.py          # ItemCRUD with owner filter
│   │
│   └── core/
│       └── security.py      # Password hashing (bcrypt)
│
├── tests/
│   └── test_users.py
├── .env.example
└── requirements.txt
```

## Quick Start

```bash
# 1. Clone and enter project
cd fastapi_pg_crud

# 2. Create virtual environment
python -m venv env
source env/bin/activate   # Windows: env\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup environment
cp .env.example .env
# Edit .env with your PostgreSQL credentials

# 5. Run the server (from src/)
cd src
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint                      | Description          |
|--------|-------------------------------|----------------------|
| GET    | /health                       | Health check         |
| POST   | /api/v1/users/                | Create user          |
| GET    | /api/v1/users/                | List all users       |
| GET    | /api/v1/users/{id}            | Get user by ID       |
| PATCH  | /api/v1/users/{id}            | Update user          |
| DELETE | /api/v1/users/{id}            | Delete user          |
| POST   | /api/v1/items/                | Create item          |
| GET    | /api/v1/items/                | List all items       |
| GET    | /api/v1/items/{id}            | Get item by ID       |
| GET    | /api/v1/items/owner/{id}      | Items by owner       |
| PATCH  | /api/v1/items/{id}            | Update item          |
| DELETE | /api/v1/items/{id}            | Delete item          |

Swagger UI → http://localhost:8000/docs
