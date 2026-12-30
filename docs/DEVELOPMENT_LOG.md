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
Background scheduling	APScheduler
Email service	SMTP
Version control	Git and GitHub
Current focus	Backend development, automated reminders, testing and documentation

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

Authentication

* User registration.
* Duplicate email checking.
* Password hashing and verification.
* JWT access-token generation.
* Protected API endpoints.
* Authenticated user profile retrieval.

Document management

* Document creation.
* Document retrieval.
* Document updates.
* Document deletion.
* Optional category association.
* Issue-date and expiry-date validation.
* Validation of empty update requests.
* Validation of empty document names during creation and updates.
* Rejection of empty and whitespace-only document names.
* Dynamic document expiry-status calculation.

Document expiry status

Expiry status is calculated dynamically in the document response using the document’s expiry date and the current date.

Condition	Expiry Status
No expiry date	No Expiry
Expiry date has passed	Expired
Expires today or within 30 days	Expiring Soon
Expires after 30 days	Active

The expiry status is calculated using a Pydantic computed field and is not stored as a separate database column.

Category management

* Category creation.
* Category retrieval.
* Category updates.
* Category deletion.
* Duplicate category checking.
* User-specific category access.
* Category ownership validation.
* Rejection of empty and whitespace-only category names.

User data isolation

* Document queries are restricted to the authenticated user.
* Category queries are restricted to the authenticated user.
* Users cannot assign documents to categories owned by other users.

2.5 Automatic Reminder System

Status: Initial implementation completed

Implemented automatic reminder generation and processing for documents with expiry dates.

Automatic reminder generation

When a user creates a document with an expiry date, the application automatically generates three reminders:

* 30 days before expiry.
* 7 days before expiry.
* 1 day before expiry.

Reminder scheduling rules:

* Reminder time: 9:00 AM.
* Timezone: Asia/Kolkata (IST).
* Reminders are stored in the reminders database table.
* Each reminder initially has pending status.
* Documents without an expiry date do not generate reminders.
* Past reminder dates are skipped.

Reminder rescheduling

When a document’s expiry date changes:

* Existing pending reminders are marked as cancelled.
* New reminders are generated using the updated expiry date.
* Previously sent reminders remain unchanged.

When an expiry date is removed:

* Existing pending reminders are cancelled.
* No new reminders are generated.

Email reminder functionality

Implemented an SMTP-based email service.

Email configuration is managed through environment variables:

* SMTP_HOST
* SMTP_PORT
* SMTP_USERNAME
* SMTP_PASSWORD
* SMTP_FROM_EMAIL

Email service responsibilities:

* Create email messages.
* Establish an SMTP connection.
* Enable TLS encryption.
* Authenticate with the configured email server.
* Send expiry reminder emails to registered user email addresses.

Gmail SMTP is configured as the initial email provider.

Actual Gmail delivery has not yet been independently verified.

In-app notifications

After successful email delivery:

* An in-app notification is created in the notifications table.
* The notification is associated with the relevant user and document.
* New notifications are initially marked as unread.
* The corresponding reminder is marked as sent.

Notification retrieval and management APIs are implemented in app/api/routes/notifications.py.

Reminder processing

Implemented process_due_reminders() in:

app/services/reminder_service.py

Processing workflow:

1. Retrieve pending reminders whose scheduled time has arrived.
2. Fetch the associated document and registered user.
3. Attempt to send the reminder email.
4. Create an in-app notification after successful email delivery.
5. Mark the reminder as sent.
6. Keep the reminder pending when email delivery fails.

Email failures are logged for troubleshooting.

Background scheduler

Integrated APScheduler 3.x into the FastAPI application.

Implementation:

* Scheduler service: app/services/scheduler_service.py
* Scheduler type: BackgroundScheduler
* Execution interval: Every 5 minutes.
* Timezone: Asia/Kolkata.
* Database sessions are created independently for background jobs.
* Database sessions are closed after processing.
* Only one instance of the reminder job is allowed to run at a time.
* Scheduler starts through FastAPI lifespan.
* Scheduler shuts down when the application stops.

The scheduler checks for due reminders every five minutes. Reminder delivery is based on the scheduled 9:00 AM IST time.

The scheduler currently runs within the FastAPI application process. A single application worker is required to avoid duplicate scheduler execution.

Known limitations

* Email delivery has not yet been verified using a real Gmail account.
* Exactly-once email delivery is not guaranteed if email succeeds but the subsequent database transaction fails.
* Automatic retries currently occur through subsequent scheduler executions when a reminder remains pending.
* Notification pagination and deletion APIs are not yet implemented.
* The scheduler requires the application to remain running.

2.6 Frontend Development

Status: Not started

Planned work:

* Build the application interface.
* Create document management pages.
* Create category management pages.
* Develop the dashboard.
* Integrate frontend components with backend APIs.
* Develop an in-app notification interface.

2.7 Automated Testing

Status: Core API and reminder test suite implemented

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
* Empty document and category names.
* Empty update requests.
* Duplicate category handling.
* Document expiry-status calculation.
* Expiry-status boundary conditions.
* Invalid application configuration.
* Automatic reminder generation.
* Reminder rescheduling.
* Cancellation of pending reminders.
* Preservation of sent reminders.
* Documents without expiry dates.
* Successful reminder email processing.
* In-app notification creation.
* Notification retrieval and latest-first ordering.
* Unread notification count.
* Marking notifications as read.
* Notification ownership and authentication.
* Email failure handling.

3. Testing History

3.1 Earlier Test Results

Stage	Tests Passed	Coverage
Initial testing milestone	25	Not recorded
Document validation milestone	30	97%
Expanded API test suite	39	99%
Name validation milestone	41	Not remeasured
Document expiry-status milestone	42	Not remeasured
Automatic reminder milestone    49      Not remeasured
Notification API milestone      56      Not remeasured

These are historical results, not separate current test counts.

3.2 Latest Confirmed Test Results

Date: 30 December 2026

Command:

python -m pytest -v

Metric  Result
Total tests     56
Passed          56
Failed          0
Execution time  6.96 seconds

Latest confirmed full test execution: 56 tests passed.

Previously measured main-process code coverage: 99%.

The 99% coverage figure is the last measured result and has not yet been remeasured after the reminder tests.

3.3 Reminder Test Results

Test Scenario	Result
Automatic reminder generation	Passed
Reminder rescheduling	Passed
Cancellation after removing expiry date	Passed
Preservation of sent reminders	Passed
No reminders without expiry date	Passed
Successful email processing	Passed
In-app notification creation	Passed
Email failure handling                  Passed
Notification retrieval and ordering    Passed
Unread notification count              Passed
Mark notification as read              Passed
Already-read notification handling     Passed
Notification ownership validation      Passed
Notification authentication             Passed

Email sending was mocked during automated tests. Real SMTP delivery has not yet been verified.

3.4 Alembic Verification

Check	Result
Initial migration generated	Passed
Migration tested on temporary database	Passed
Existing database baseline	Passed
alembic current	Revision d80c14b5eb34 (head)
alembic check	No new upgrade operations detected

4. Dependency and Testing Changes

Dependencies included in requirements.txt:

* fastapi
* uvicorn
* sqlalchemy
* psycopg
* pydantic
* pydantic-settings
* alembic
* python-dotenv
* pwdlib
* email-validator
* PyJWT
* pytest
* pytest-cov
* httpx2
* APScheduler

APScheduler version installed: 3.11.4.

The HTTPX-related dependency update resolved the previously observed Starlette/TestClient deprecation warning.

5. Version Control and Repository

Status: Automatic reminder implementation is committed and pushed. Notification Management API changes are currently local and uncommitted.

Completed:

* Initial Git repository created.
* Main branch configured.
* GitHub repository created.
* Remote origin configured.
* Initial project commit pushed.
* README, API and technical documentation updates committed and pushed.
* Gitleaks used to scan the project and Git history for exposed secrets.
* Alembic configuration and initial database migration committed and pushed.
* Development documentation updates committed and pushed.
* Document and category name validation changes committed and pushed.
* Dynamic document expiry-status implementation committed and pushed.

Latest confirmed pushed commit:

9e95be8 — Add automatic document expiry reminders

Repository:

https://github.com/MRahilKhan/LifeLedger

Current local, uncommitted changes include:

* Notification API routes.
* Notification response schemas.
* Notification API tests.
* Notification router registration.
* Notification-related documentation updates.

Local .env contains private configuration and must never be committed or pushed.

6. Current Development Priorities

Recently completed work:

* Document creation name validation.
* Category creation name validation.
* Empty and whitespace-only input rejection.
* Dynamic document expiry-status calculation.
* Expiry-status boundary testing for 30 and 31 days.
* Automatic reminder generation.
* Reminder rescheduling and cancellation.
* SMTP email service implementation.
* In-app notification creation during reminder processing.
* APScheduler integration.
* FastAPI scheduler lifecycle integration.
* Full test suite verification: 56 passed.

Next development priorities:

1. Verify actual Gmail SMTP email delivery.
2. Complete review and commit of Notification Management APIs.
3. Add renewal-history operations.
4. Develop dashboard functionality.
5. Start frontend development after backend functionality is sufficiently stable.
6. Review and commit the automatic reminder implementation.

Database migration management is configured through Alembic.

Deployment has not yet been completed.
