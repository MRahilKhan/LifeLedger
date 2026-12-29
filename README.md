# LifeLedger

### Personal Document & Expiry Management System

LifeLedger is a backend-focused web application designed to help users organize and manage important personal records in one place.

It provides secure user authentication, document management, category organization and user-specific data access.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Alembic | Database migrations |
| Pydantic | Data validation |
| JWT | Authentication |
| Pytest | Automated testing |
| Git & GitHub | Version control |

## Implemented Features

### Authentication
- User registration and login
- Password hashing
- JWT-based authentication
- Protected API endpoints

### Document Management
- Create, retrieve, update and delete documents
- Optional document categories
- Issue date and expiry date validation
- User-specific document access

### Category Management
- Create, retrieve, update and delete categories
- Duplicate category validation
- User-specific category access

### Data Validation & Security
- Pydantic request validation
- JWT token validation
- Protected database access
- User ownership validation
- Environment-based configuration

## Project Structure

```text
LifeLedger/
├── app/
│   ├── api/
│   │   └── routes/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── schemas/
│   └── main.py
├── docs/
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
