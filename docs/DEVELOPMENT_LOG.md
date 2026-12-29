# LifeLedger – Development Log

This document tracks development progress, completed tasks, technical learning and important changes made during the LifeLedger project.

## Project Information

- Project Name: LifeLedger
- Backend: Python + FastAPI
- Database: PostgreSQL
- Frontend: HTML, CSS, Bootstrap, JavaScript
- Development Status: Backend Development and Testing

## Development History

### Phase 1: Project Initialization

Status: Completed

Tasks:

- Created the LifeLedger project directory.
- Created the initial folder structure.
- Created documentation files.
- Initialized Git.
- Configured .gitignore.
- Verified that .env files are ignored by Git.

### Phase 2: Project Documentation

Status: Completed

Documents:

- PROJECT_OVERVIEW.md
- REQUIREMENTS.md
- ARCHITECTURE.md
- DATABASE_DESIGN.md
- API_DOCUMENTATION.md
- DEVELOPMENT_LOG.md
- DECISIONS.md
- SECURITY_GUIDELINES.md

### Phase 3: Environment Setup

Status: Completed

Tasks:

- Configured Python virtual environment.
- Installed project dependencies.
- Configured PostgreSQL.
- Created the LifeLedger database.
- Configured environment variables.
- Configured application database connection.

### Phase 4: Database Development

Status: In Progress

Completed tasks:

- Created SQLAlchemy database models.
- Implemented user, document and category models.
- Established database relationships.
- Configured SQLAlchemy sessions.
- Connected FastAPI with PostgreSQL.
- Created a separate test database.

Remaining tasks:

- Review database constraints and relationships.
- Review and implement database migrations where required.
- Practice advanced SQL queries.

### Phase 5: Backend Development

Status: In Progress

Completed tasks:

- Created FastAPI application.
- Implemented user registration.
- Implemented user login.
- Implemented password hashing.
- Implemented JWT authentication.
- Implemented protected API endpoints.
- Implemented document CRUD operations.
- Implemented category CRUD operations.
- Implemented user-specific data access.
- Added document input validation.
- Added document issue-date and expiry-date validation.
- Added category ownership validation.
- Added empty document update validation.

Remaining tasks:

- Implement expiry status calculation.
- Implement reminder management.
- Implement notification management.
- Implement renewal history.
- Implement dashboard statistics.

### Phase 6: Frontend Development

Status: Pending

Planned tasks:

- Create application pages.
- Build dashboard.
- Build document management interface.
- Build category management interface.
- Integrate frontend with backend APIs.

### Phase 7: Testing and Deployment

Status: In Progress

Completed tasks:

- Configured Pytest.
- Created automated API tests.
- Configured a separate test database.
- Tested authentication endpoints.
- Tested document CRUD operations.
- Tested category CRUD operations.
- Tested user-specific data access.
- Tested invalid authentication tokens.
- Tested invalid category references.
- Tested empty document updates.
- Tested empty document names.
- Tested invalid document dates.
- Configured pytest-cov for code coverage.

Latest testing results:

- Total tests: 30
- Passed: 30
- Failed: 0
- Warnings: 1 (Starlette/httpx deprecation warning)

Last measured code coverage: 97% (with 28 tests).
Coverage needs to be measured again after the latest two tests.

Remaining tasks:

- Review uncovered code.
- Improve test coverage where appropriate.
- Investigate dependency deprecation warning.
- Perform integration testing.
- Prepare deployment.

## Recent Development Session

Date: 29 December 2026

Tasks completed:

- Added validation for empty document update requests.
- Added validation for whitespace-only document names.
- Added invalid category validation during document updates.
- Added invalid expiry-date validation during document creation.
- Added invalid expiry-date validation during document updates.
- Updated REQUIREMENTS.md to reflect implemented functionality.
- Increased automated test count from 25 to 30.

Concepts practised:

- FastAPI request validation.
- Pydantic field validators.
- HTTP status codes (400, 404 and 422).
- Pytest test cases.
- API authentication during testing.
- Code coverage analysis.

## Development Notes

Every meaningful development session should record:

- Date
- Task completed
- Concepts learned
- Problems encountered
- Solutions implemented
- Test results
- Next planned task

## Latest Testing Update – 29 December 2026

- Total automated tests: 30
- Passed: 30
- Failed: 0
- Overall code coverage: 97%
- Uncovered statements: 9
- Document API coverage: 100%
- Document schema coverage: 100%
- Remaining warning: Starlette/httpx deprecation warning.

All document API and document schema statements are now covered by automated tests.

## Latest Testing Update – 29 December 2026

- Total automated tests: 39
- Passed: 39
- Failed: 0
- Main-process code coverage: 99%
- Uncovered statements in main-process coverage: 2
- Authentication API coverage: 100%
- Documents API coverage: 100%
- Document schema coverage: 100%
- Category API coverage: 100%

Additional configuration tests:
- Verified missing SECRET_KEY raises ValueError.
- Verified missing DATABASE_URL raises ValueError.

Note: These configuration tests execute in separate Python subprocesses.
Their execution is not included in the default pytest-cov measurement.
The remaining two statements are startup configuration safeguards.

## Dependency and Testing Update – 29 December 2026

### Dependency Management

- Added pytest to requirements.txt.
- Added pytest-cov to requirements.txt.
- Added httpx2 to requirements.txt.
- Updated testing dependencies to support the current Starlette TestClient.

### Latest Test Results

- Total tests: 39
- Passed: 39
- Failed: 0
- Warnings: 0
- Main-process code coverage: 99%.

### Issue Resolved

- Resolved the Starlette/httpx deprecation warning by installing httpx2.
- Verified that all 39 tests pass without warnings.
