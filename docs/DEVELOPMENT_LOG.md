LifeLedger – Development Log

1. Project Information

Property	Details
Project	LifeLedger
Backend	Python, FastAPI
Database	PostgreSQL
ORM	SQLAlchemy
Database migrations	Alembic
Validation	Pydantic
Authentication	JWT Bearer
Testing	Pytest, HTTPX, pytest-cov
Version control	Git and GitHub
Current focus	Backend development, validation, testing and documentation

2. Development Milestones

2.1 Project Initialization

Status: Completed

* Created the LifeLedger project directory and initial folder structure.
* Created the initial project documentation.
* Set up the Python virtual environment.
* Initialized the Git repository.
* Configured .gitignore.
* Verified that local environment files are excluded from Git.
* Created a safe .env.example containing placeholder configuration values.

2.2 Environment and Database Setup

Status: Completed

* Installed the required Python dependencies.
* Installed and configured PostgreSQL.
* Created the lifeledger database.
* Created the application database role.
* Configured database connection settings through environment variables.
* Implemented SQLAlchemy engine and session configuration.
* Created a separate lifeledger_test database for automated testing.

2.3 Database Development and Migrations

Status: Initial schema and migration workflow completed

Implemented SQLAlchemy models for:

* User
* Category
* Item
* Reminder
* Notification
* RenewalHistory

Additional work completed:

* Established foreign key relationships.
* Added unique constraints.
* Added document expiry-date constraints.
* Added reminder-status validation constraints.
* Added renewal-date validation constraints.
* Implemented composite foreign keys to maintain user ownership across related records.
* Configured database sessions for API operations.

Alembic integration:

* Initialized Alembic for database migration management.
* Configured Alembic to use the application’s SQLAlchemy engine and model metadata.
* Generated the initial migration for all six database tables.
* Reviewed the generated migration and its constraints.
* Tested migration creation and execution using a temporary PostgreSQL database.
* Baseline-stamped the existing lifeledger database without recreating existing tables or data.
* Verified the existing database against SQLAlchemy models using alembic check.
* Confirmed the current migration revision using alembic current.

Migration verification:

* Current revision: d80c14b5eb34
* Migration status: head
* Schema differences: None detected.

2.4 Backend Development

Status: Core functionality implemented

Implemented the FastAPI application and the following functionality.

Authentication:

* User registration.
* Duplicate email checking.
* Password hashing and verification.
* JWT access-token generation.
* Protected API endpoints.
* Authenticated user profile retrieval.

Document management:

* Document creation.
* Document retrieval.
* Document updates.
* Document deletion.
* Optional category association.
* Issue-date and expiry-date validation.
* Validation of empty update requests.
* Validation of empty document names during creation and updates.
* Rejection of empty and whitespace-only document names during creation.

Category management:

* Category creation.
* Category retrieval.
* Category updates.
* Category deletion.
* Duplicate category checking.
* User-specific category access.
* Category ownership validation.
* Rejection of empty and whitespace-only category names during creation and updates.

User data isolation:

* Document queries are restricted to the authenticated user.
* Category queries are restricted to the authenticated user.
* Users cannot assign documents to categories owned by other users.

2.5 Frontend Development

Status: Not started

Planned work:

* Build the application interface.
* Create document management pages.
* Create category management pages.
* Develop the dashboard.
* Integrate frontend components with backend APIs.

2.6 Automated Testing

Status: Core API test suite implemented

Testing infrastructure:

* Configured Pytest.
* Configured HTTPX for API testing.
* Created a separate test database.
* Added database reset functionality for test isolation.
* Configured pytest-cov for coverage reporting.

Test coverage includes:

* User registration and login.
* Authentication and invalid tokens.
* Document CRUD operations.
* Category CRUD operations.
* User-specific data access.
* Invalid category references.
* Document date validation.
* Empty document and category names during creation.
* Empty update requests.
* Duplicate category handling.
* Invalid application configuration.

3. Testing History

3.1 Earlier Test Results

During development, the test suite progressed through earlier milestones:

Stage	Tests passed	Coverage
Initial testing milestone	25	Not recorded
Document validation milestone	30	97%
Expanded API test suite	39	99%
Latest validation milestone	41	Not remeasured

These are historical results, not separate current test counts.

3.2 Latest Confirmed Test Results

Date: 29 December 2026

Command:

python -m pytest -v

Metric	Result
Total tests	41
Passed	41
Failed	0
Warnings	0

Latest confirmed full test execution: 41 tests passed.

Previously measured main-process code coverage: 99%.

Previous coverage report:

* Authentication API: 100%.
* Document API: 100%.
* Document schemas: 100%.
* Category API: 100%.

Two configuration error-handling statements remained uncovered in the previous main-process coverage report:

* Missing SECRET_KEY in app/core/config.py.
* Missing DATABASE_URL in app/database/connection.py.

Additional tests verify these missing-configuration scenarios through separate Python subprocesses. Their execution is not included in the default main-process coverage measurement.

The 99% coverage figure is the last measured result and has not yet been remeasured after the latest validation tests.

3.3 Alembic Verification

Latest verification:

Check	Result
Initial migration generated	Passed
Migration tested on temporary database	Passed
Existing database baseline	Passed
alembic current	Revision d80c14b5eb34 (head)
alembic check	No new upgrade operations detected

4. Dependency and Testing Changes

The following dependencies are included in requirements.txt:

* pytest
* pytest-cov
* httpx2
* alembic

The HTTPX-related dependency update resolved the previously observed Starlette/TestClient deprecation warning.

The latest confirmed test run completed with all 41 tests passing and no warnings.

5. Version Control and Repository

Status: GitHub repository synchronised through the latest confirmed push.

* Initial Git repository created.
* Main branch configured.
* GitHub repository created.
* Remote origin configured.
* Initial project commit pushed.
* README, API and technical documentation updates committed and pushed.
* Gitleaks used to scan the project and Git history for exposed secrets.
* Alembic configuration and initial database migration committed and pushed.
* Alembic development documentation committed and pushed.

Latest confirmed commit:

145fd24 — Document Alembic migration setup

Repository:

https://github.com/MRahilKhan/LifeLedger

The latest document and category validation changes are currently uncommitted.

6. Current Development Priorities

The next development work should focus on:

1. Implementing document expiry-status calculation.
2. Developing reminder scheduling and processing.
3. Implementing notification functionality.
4. Adding renewal-history operations.
5. Developing dashboard functionality.
6. Starting frontend development after the backend functionality is sufficiently stable.

Completed validation work:

* Document creation name validation.
* Category creation name validation.
* Empty and whitespace-only input rejection.
* Full test suite verification: 41 passed.

Database migration management is now configured through Alembic.

Deployment has not yet been completed.
