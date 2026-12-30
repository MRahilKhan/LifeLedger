LifeLedger – Software Requirements

1. Project Description

LifeLedger is a personal document and expiry management application. It helps users store important document information, organise records into categories, monitor expiry dates and receive automatic reminders before documents expire.

The application is being developed using Python, FastAPI and PostgreSQL.

This document defines the functional and non-functional requirements, together with the current implementation status of each major feature.

⸻

2. Functional Requirements

2.1 User Authentication

The system must:

* Allow users to register with their full name, email address and password.
* Allow registered users to log in using their credentials.
* Store passwords as secure hashes rather than plain text.
* Generate access tokens after successful authentication.
* Validate access tokens before allowing access to protected endpoints.
* Restrict users to their own documents and categories.
* Provide authenticated user profile information.

Status: Implemented.

2.2 Document Management

The system must allow authenticated users to:

* Create document records.
* Retrieve their own documents.
* Update existing document records.
* Delete their documents.
* Associate documents with their own categories.

Each document can contain:

Field	Requirement
Name	Required
Category	Optional
Issuer	Optional
Issue date	Optional
Expiry date	Optional
Notes	Optional

Validation requirements:

* Document names must not be empty or contain only whitespace.
* Expiry dates must be later than issue dates when both dates are provided.
* Empty update requests must be rejected.
* Users must not assign documents to categories owned by another user.
* Users must not retrieve, update or delete another user’s documents.

Status: Implemented.

2.3 Category Management

The system must allow authenticated users to:

* Create categories.
* Retrieve their existing categories.
* Update category details.
* Delete categories.
* Organise multiple documents under one category.

Additional requirements:

* Category names must not be empty or contain only whitespace.
* Category names must be unique for each user.
* Users must not access or modify categories belonging to other users.
* Deleting a category must not delete its associated documents. Those documents should remain available without a category.

Status: Implemented.

2.4 Expiry Tracking

The system must support monitoring document expiry dates.

Expiry statuses are calculated dynamically:

Condition	Status
No expiry date	No Expiry
Expiry date has passed	Expired
Expires today or within 30 days	Expiring Soon
Expires after 30 days	Active

Additional requirements:

* Expiry status must be calculated using the current date.
* Expiry status must not require a separate database column.
* Documents without an expiry date must not be classified as expired.

Status: Implemented.

2.5 Automatic Reminder Management

The system must automatically generate reminders when users create documents with expiry dates.

Reminder requirements:

* Generate a reminder 30 days before expiry.
* Generate a reminder 7 days before expiry.
* Generate a reminder 1 day before expiry.
* Schedule reminders for 9:00 AM Indian Standard Time (IST).
* Store reminder dates and statuses in the reminders table.
* Skip reminder dates that have already passed.
* Avoid generating reminders for documents without expiry dates.

Reminder status values:

Status	Description
pending	Reminder is waiting to be processed
sent	Reminder email was successfully sent and processing completed
cancelled	Reminder is no longer required

Reminder update requirements:

* When a document expiry date changes, existing pending reminders must be cancelled.
* New reminders must be generated using the updated expiry date.
* Previously sent reminders must remain unchanged.
* When an expiry date is removed, pending reminders must be cancelled.

Status: Implemented.

2.6 Automatic Reminder Processing

The system must automatically identify and process reminders whose scheduled time has arrived.

Processing requirements:

* Retrieve pending reminders that are due.
* Retrieve the associated document and registered user.
* Attempt to send an email reminder.
* Create an in-app notification after successful email delivery.
* Mark successfully processed reminders as sent.
* Keep reminders pending when email delivery fails.
* Log email delivery failures for troubleshooting.

Background processing requirements:

* Use APScheduler for scheduled reminder processing.
* Execute reminder checks every five minutes.
* Use Asia/Kolkata as the scheduler timezone.
* Create independent database sessions for background jobs.
* Close database sessions after processing.
* Prevent overlapping executions of the same scheduler job.

Status: Implemented.

Note: The scheduler runs within the FastAPI application process. The application must remain running for automatic processing.

2.7 Email Notifications

The system must send reminder emails to the registered email address associated with the document owner.

Email requirements:

* Use SMTP for email delivery.
* Retrieve recipient email addresses from the users table.
* Use TLS encryption for SMTP connections.
* Store SMTP credentials in environment variables.
* Avoid hardcoding email credentials in application source code.
* Log email delivery failures.
* Keep failed reminders pending for subsequent processing attempts.

Initial email provider: Gmail SMTP.

Email configuration:

Setting	Purpose
SMTP_HOST	SMTP server hostname
SMTP_PORT	SMTP server port
SMTP_USERNAME	SMTP authentication username
SMTP_PASSWORD	SMTP authentication password
SMTP_FROM_EMAIL	Sender email address

Status: Implementation completed.

Actual Gmail email delivery has not yet been independently verified.

2.8 In-App Notifications

The system must maintain notifications related to important document events.

Requirements:

* Generate an in-app notification after successful reminder email delivery.
* Associate notifications with the relevant user.
* Associate notifications with the relevant document when available.
* Store notification messages in the notifications table.
* Initially mark new notifications as unread.
* Preserve notifications when their associated document is deleted.

Implemented API functionality:

* Retrieve notifications belonging to the authenticated user.
* Retrieve the unread notification count.
* Mark notifications as read.
* Return notifications in latest-first order.
* Restrict notification access to the owning user.
* Return HTTP 404 when attempting to mark an unknown or another user's notification as read.
* Allow already-read notifications to be marked as read successfully.

API endpoints:

* GET /notifications
* GET /notifications/unread-count
* PATCH /notifications/{notification_id}/read

Status:

* Notification database model: Implemented.
* Automatic notification creation: Implemented.
* Notification retrieval and management APIs: Implemented.

2.9 Renewal History

The system must maintain a history of document renewals.

Each renewal record should support:

* Previous expiry date.
* New expiry date.
* Renewal date.
* Additional notes.

Users should eventually be able to retrieve renewal history associated with their documents.

Status:

* Database model: Implemented.
* Renewal-history API operations: Planned.

2.10 Dashboard

The application should provide a dashboard containing useful document statistics.

Planned information includes:

* Total number of documents.
* Active documents.
* Documents approaching expiry.
* Expired documents.
* Recently updated documents.
* Category-wise document summaries.

Status: Planned.

⸻

3. Non-Functional Requirements

3.1 Security

* Passwords must never be stored as plain text.
* Sensitive configuration must be loaded from environment variables.
* Incoming API data must be validated.
* Protected endpoints must validate authentication tokens.
* Users must not be able to access another user’s records.
* Database relationships must enforce appropriate ownership constraints.
* SMTP credentials must not be committed to version control.
* Email connections must use TLS encryption.

3.2 Performance

* Database queries should retrieve only the required records.
* Database indexes should support frequently used queries.
* Pagination should be introduced for large document collections.
* Background jobs should avoid overlapping executions.
* API response times should remain reasonable as the application grows.

3.3 Reliability

* Database transactions should protect write operations.
* Errors should return appropriate HTTP responses.
* Database sessions must be properly closed.
* Important application operations should be logged.
* Automated tests should verify critical functionality.
* Failed email attempts should not incorrectly mark reminders as sent.
* Background processing should recover pending reminders during subsequent scheduler executions.

Known limitation:

Exactly-once email delivery is not guaranteed if an email succeeds but the subsequent database transaction fails. Duplicate prevention and stronger retry handling may be introduced in a future improvement.

3.4 Maintainability

* The application should follow a modular structure.
* API routes, schemas, database models and configuration should remain separate.
* Database schema changes should be managed through migrations.
* Reusable business logic should be separated from route handlers.
* Email delivery and background scheduling should remain separate services.
* Automated tests should be maintained alongside new features.

3.5 Data Integrity

* Each document must belong to a valid user.
* Each category must belong to a valid user.
* Document-category relationships must respect user ownership.
* Expiry dates must be later than issue dates when both are present.
* Category names must be unique within the same user’s account.
* Reminder records must reference valid documents.
* Notification records must reference valid users.
* Reminder statuses must contain only supported values.

⸻

4. Initial Development Scope

The initial backend development focused on establishing the application’s core functionality.

The implemented scope includes:

* FastAPI application setup.
* PostgreSQL database integration.
* SQLAlchemy data models.
* Alembic database migrations.
* User registration and authentication.
* JWT-based access control.
* Document CRUD operations.
* Category CRUD operations.
* User-specific data access.
* Request and response validation.
* Document date validation.
* Dynamic document expiry-status calculation.
* Automatic reminder generation.
* Reminder rescheduling and cancellation.
* SMTP email service implementation.
* In-app notification creation.
* Notification retrieval and ordering.
* Unread notification count.
* Marking notifications as read.
* Notification ownership and authentication.
* APScheduler background processing.
* Automated API and reminder testing.

The following features remain outside the currently implemented scope:

* Renewal-history API operations.
* Dashboard statistics.
* Frontend interface.
* Document attachment uploads.
* Production deployment.

⸻

5. Current Development Status

5.1 Implemented

Feature	Current Status
User registration	Implemented
User login	Implemented
Password hashing and verification	Implemented
JWT authentication	Implemented
Authenticated user profile	Implemented
Document creation	Implemented
Document retrieval	Implemented
Document updating	Implemented
Document deletion	Implemented
Category creation	Implemented
Category retrieval	Implemented
Category updating	Implemented
Category deletion	Implemented
User-specific document access	Implemented
User-specific category access	Implemented
Category ownership validation	Implemented
Document expiry-date validation	Implemented
Empty document and category name validation	Implemented
Dynamic document expiry status	Implemented
Automatic reminder generation	Implemented
Reminder rescheduling and cancellation	Implemented
Automatic reminder processing	Implemented
SMTP email service	Implemented
In-app notification creation	Implemented
Notification retrieval API	Implemented
Unread notification count API	Implemented
Mark notification as read API	Implemented
Notification ownership validation	Implemented
APScheduler integration	Implemented
FastAPI scheduler lifecycle integration	Implemented
Automated reminder processing tests	Implemented

5.2 Database Models Available

The following models exist in the database layer:

* User
* Category
* Item
* Reminder
* Notification
* RenewalHistory

The presence of a model does not necessarily mean its complete business functionality or API endpoints have been implemented.

5.3 Planned

* Renewal-history operations.
* Dashboard statistics.
* Document filtering and pagination.
* Frontend development.
* Document attachment management.
* Improved email retry and duplicate-prevention mechanisms.
* Production deployment and scheduler configuration.

⸻

6. Testing Requirements and Results

Automated testing uses Pytest and HTTPX.

Testing infrastructure includes:

* Separate test database.
* Database reset functionality for test isolation.
* API endpoint testing.
* Authentication testing.
* Request validation testing.
* Reminder generation and processing tests.
* Mocked email delivery for automated tests.

Latest confirmed full test execution:

Command:

python -m pytest -v

Metric	Result
Total tests     56
Passed          56
Failed          0
Execution time  6.96 seconds

Additional reminder scenarios tested:

* Automatic reminder generation.
* Reminder rescheduling.
* Cancellation of pending reminders.
* Preservation of sent reminders.
* No reminders for documents without expiry dates.
* Successful reminder processing.
* In-app notification creation.
* Email failure handling.

Note: Automated email tests use mocked SMTP delivery. Actual Gmail delivery has not yet been verified.

⸻

7. Future Scope

After the core backend functionality is stable, the application can be extended with:

1. Notification pagination and deletion.
2. Document renewal tracking.
3. Dashboard and reporting.
4. Advanced search and filtering.
5. Secure document attachments.
6. A responsive frontend interface.
7. Improved email retry and duplicate-prevention mechanisms.
8. Production deployment and background scheduler management.
