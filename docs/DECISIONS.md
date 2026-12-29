LifeLedger – Technical Decisions

This document records important technical decisions made during LifeLedger development.

1. Backend Framework

Decision: FastAPI

Reason:

* Modern Python framework.
* Supports REST API development.
* Automatic API documentation.
* Built-in request validation through Pydantic.
* Supports asynchronous programming.

2. Database

Decision: PostgreSQL

Reason:

* Reliable relational database.
* Supports foreign keys and constraints.
* Supports complex SQL queries.
* Suitable for structured application data.

3. Database Interaction

Decision: SQLAlchemy

Reason:

* Provides ORM functionality.
* Allows interaction with PostgreSQL using Python.
* Supports relationships between database tables.

Learning decision: Raw SQL will be learned and practised before relying heavily on SQLAlchemy.

4. Database Migrations

Decision: Alembic

Reason:

* Tracks database schema changes.
* Allows controlled database upgrades.
* Works with SQLAlchemy.

5. Data Validation

Decision: Pydantic

Reason:

* Validates incoming API data.
* Helps maintain consistent request and response structures.
* Integrates with FastAPI.

6. Frontend

Decision: HTML, CSS, Bootstrap and JavaScript.

Reason:

* Keeps the initial frontend simple.
* Allows us to focus on backend and database fundamentals.
* Supports responsive user interfaces.

7. Authentication

Decision: Secure password hashing and token-based authentication.

Reason:

* Protects user accounts.
* Supports authenticated API requests.
* Prevents unauthorized access.

8. Background Tasks

Initial decision: APScheduler.

Reason:

* Can periodically check upcoming expiry dates.
* Suitable for the initial reminder system.

More advanced background processing can be considered if application requirements increase.

9. Testing

Decision: Pytest.

Reason:

* Supports unit testing.
* Supports API testing.
* Helps identify bugs during development.

10. Version Control

Decision: Git.

Reason:

* Tracks code changes.
* Maintains development history.
* Helps manage project versions.

11. Development Principles

* Understand before implementing.
* Design the database before building APIs.
* Keep business logic separate from API routes.
* Follow secure coding practices.
* Test every major feature.
* Avoid unnecessary dependencies.
* Document important architectural changes.