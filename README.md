# LifeLedger

### Personal Document & Expiry Management System

LifeLedger is a backend application built with Python and FastAPI to help users manage important personal documents and their expiry information.

It provides secure authentication, document management, category organisation and user-specific data access through REST APIs.

**Backend:** Python, FastAPI and PostgreSQL.

## 1. Features

### Authentication
- User registration and login.
- Secure password hashing.
- JWT Bearer authentication.
- Protected API endpoints.
- Authenticated user profile retrieval.

### Document Management
- Create, retrieve, update and delete documents.
- Associate documents with categories.
- Store issuer, issue date, expiry date and notes.
- Validate document expiry dates.
- Restrict document access to the owning user.

### Category Management
- Create, retrieve, update and delete categories.
- Prevent duplicate category names for the same user.
- Maintain user-specific categories.
- Validate category ownership when assigning documents.

### Database and Testing
- PostgreSQL database integration.
- SQLAlchemy ORM.
- Database-level foreign key and check constraints.
- Separate test database.
- Automated API tests using Pytest.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Pydantic | Request validation and response schemas |
| PyJWT | JWT authentication |
| pwdlib | Password hashing |
| Alembic | Database migrations |
| Pytest | Automated testing |
| HTTPX | API testing |
| pytest-cov | Code coverage |
| Git and GitHub | Version control |

## 3. Project Structure

```text
LifeLedger/
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── auth.py
│   │       ├── categories.py
│   │       └── documents.py
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── schemas/
│   └── main.py
├── docs/
├── tests/
│   ├── conftest.py
│   └── test_main.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
## 4. Prerequisites

- Python 3.14 or a compatible version.
- PostgreSQL.
- Git.

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/MRahilKhan/LifeLedger.git
cd LifeLedger
```

### Step 2: Create virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Configure environment variables

```bash
cp .env.example .env
```

Configure your database connection and secure application secret inside `.env`.

```env
DATABASE_URL=postgresql+psycopg://YOUR_DB_USER:YOUR_DB_PASSWORD@localhost:5432/lifeledger
SECRET_KEY=YOUR_SECURE_RANDOM_SECRET_KEY
```

Never commit `.env` or expose its credentials.

### Step 5: Prepare PostgreSQL

Create the `lifeledger` database and configure a database user with the required permissions.

## 6. Running the Application

```bash
python -m uvicorn app.main:app --reload
```

Application: `http://127.0.0.1:8000`

Swagger UI: `http://127.0.0.1:8000/docs`

ReDoc: `http://127.0.0.1:8000/redoc`

## 7. Running Tests

The project uses a separate PostgreSQL test database named `lifeledger_test`.

Run tests:

```bash
python -m pytest -v
```

Run tests with coverage:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

**Important:** Tests reset the test database. Never configure the test suite to use a database containing important application data.

## 8. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a user |
| POST | `/auth/login` | Authenticate a user |
| GET | `/auth/me` | Retrieve authenticated user profile |
| GET | `/items` | Retrieve the user's documents |
| POST | `/documents` | Create a document |
| PATCH | `/documents/{item_id}` | Update a document |
| DELETE | `/documents/{item_id}` | Delete a document |
| POST | `/categories` | Create a category |
| GET | `/categories` | Retrieve categories |
| PATCH | `/categories/{category_id}` | Update a category |
| DELETE | `/categories/{category_id}` | Delete a category |

All endpoints except registration and login require JWT Bearer authentication.

## 9. Current Development Status

### Implemented
- User authentication.
- Document CRUD operations.
- Category CRUD operations.
- User-specific data isolation.
- Database models and relationships.
- Request validation.
- Automated API testing.

### Planned
- Automated expiry-status calculation.
- Reminder scheduling and processing.
- Notification management.
- Renewal-history operations.
- Dashboard functionality.
- Frontend interface.

## 10. Technical Documentation

| Document | Description |
|---|---|
| [Architecture](docs/ARCHITECTURE.md) | Backend architecture and request flow |
| [Database Design](docs/DATABASE_DESIGN.md) | Database tables, relationships and constraints |
| [API Documentation](docs/API_DOCUMENTATION.md) | API endpoints, request formats and responses |
| [Requirements](docs/REQUIREMENTS.md) | Functional and non-functional requirements |

## 11. Repository

[LifeLedger on GitHub](https://github.com/MRahilKhan/LifeLedger)

---

LifeLedger is an ongoing backend development project focused on Python development, API engineering and database management.