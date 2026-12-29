LifeLedger – Technical Decisions

1. Purpose

This document records the main technical decisions made during the development of LifeLedger.

It explains why each technology or approach was selected and whether it is currently implemented or planned.

2. Backend Framework

Decision: Python with FastAPI

Status: Implemented

Reasons:

* Provides a lightweight framework for building REST APIs.
* Integrates with Pydantic for request validation.
* Generates interactive API documentation through OpenAPI.
* Supports dependency injection for database sessions and authentication.
* Provides flexibility for adding additional backend functionality.

FastAPI is used as the main backend framework for LifeLedger.

3. Database

Decision: PostgreSQL

Status: Implemented

Reasons:

* Provides reliable relational data storage.
* Supports foreign keys, unique constraints and check constraints.
* Supports transactions and structured queries.
* Provides suitable data-integrity controls for user-specific records.

PostgreSQL stores user accounts, categories, documents and the supporting records defined by the application models.

4. Database Interaction

Decision: SQLAlchemy ORM

Status: Implemented

Reasons:

* Allows database operations through Python objects.
* Provides model definitions for database tables.
* Supports relationships and database constraints.
* Integrates with PostgreSQL and FastAPI.

Additional learning decision:

Raw SQL is an important part of the development process. SQL fundamentals, including SELECT, INSERT, UPDATE, DELETE, JOIN, constraints and transactions, should be understood alongside ORM-based development.

SQLAlchemy is used for application database operations, while direct SQL practice helps build a better understanding of how database queries work.

5. Database Migrations

Decision: Alembic

Status: Dependency included; migration workflow to be verified.

Reasons:

* Supports version-controlled database schema changes.
* Provides migration and rollback operations.
* Integrates with SQLAlchemy models.
* Helps maintain database consistency as the application evolves.

Database schema changes should be managed through migration scripts rather than relying on manual production database modifications.

6. Data Validation

Decision: Pydantic

Status: Implemented

Reasons:

* Validates incoming API request data.
* Supports required and optional fields.
* Provides type and format validation.
* Defines consistent response structures.
* Integrates directly with FastAPI.

Pydantic schemas are maintained separately from SQLAlchemy database models.

7. Authentication and Security

Decision: JWT Bearer Authentication with password hashing.

Status: Implemented

Technologies:

* PyJWT for access-token generation and validation.
* pwdlib for password hashing and verification.

Reasons:

* Passwords must not be stored as plain text.
* Protected endpoints need authenticated user identification.
* JWT tokens allow clients to authenticate API requests.
* Token expiration limits the lifetime of access credentials.

Current authentication configuration:

Property	Decision
Authentication method	JWT Bearer
Signing algorithm	HS256
Access-token lifetime	30 minutes
Secret key	Environment variable
Password handling	Hashing and verification through pwdlib

Sensitive configuration is maintained outside the application source code.

8. Frontend Technology

Decision: HTML, CSS, Bootstrap and JavaScript.

Status: Planned

Reasons:

* Keeps the initial frontend technology stack straightforward.
* Provides the components required for a responsive interface.
* Allows the frontend to communicate with the FastAPI backend.
* Keeps the initial development focus on Python, APIs and database fundamentals.

Frontend development will be considered after the core backend functionality is stable.

9. Background Processing

Decision: APScheduler for initial scheduled tasks.

Status: Planned

Reasons:

* Can execute tasks at configured intervals.
* Can support periodic document expiry checks.
* Can provide a starting point for scheduled reminder processing.

The initial requirement is to check upcoming document expirations and process reminders.

A more advanced background-processing solution can be considered if future requirements demand distributed task execution or more complex scheduling.

10. Testing

Decision: Pytest

Status: Implemented

Supporting technology: HTTPX

Reasons:

* Supports automated testing of Python functions and application behaviour.
* Integrates with FastAPI’s test client.
* Helps verify authentication and API responses.
* Allows database operations to be tested against a separate test database.
* Supports test coverage reporting.

Automated tests are maintained in the tests/ directory.

The test suite is intended to be extended whenever new application functionality is introduced.

11. Version Control

Decision: Git and GitHub

Status: Implemented

Reasons:

* Maintains a history of source-code changes.
* Allows changes to be reviewed and tracked.
* Supports organised commits.
* Provides remote repository backup and collaboration capabilities.

The project uses Git for local version control and GitHub for remote repository hosting.

12. Development Principles

The following principles guide implementation decisions:

1. Understand the requirement before writing code.
2. Design database structures before implementing dependent API functionality.
3. Keep API routes, schemas, database models and configuration organised separately.
4. Understand SQL fundamentals alongside ORM development.
5. Enforce authentication and user-level data ownership.
6. Validate incoming data at the API boundary.
7. Use database constraints to protect data integrity.
8. Write automated tests for implemented functionality.
9. Update technical documentation when implementation decisions change.
10. Avoid adding dependencies without a clear requirement.
11. Keep secrets and sensitive configuration out of version control.

13. Revisiting Technical Decisions

Technical decisions may be reviewed when application requirements change.

Any significant change to the framework, database, authentication approach or background-processing strategy should be documented with its reason and impact on the existing implementation.
