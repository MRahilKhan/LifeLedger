LifeLedger – Software Requirements

1. Project Description

LifeLedger is a personal document and expiry management application. It is intended to help users store important document information, organise records into categories and keep track of expiry dates and renewals.

The application is being developed with Python, FastAPI and PostgreSQL.

This document defines the functional and non-functional requirements, together with the implementation status of each major feature.

2. Functional Requirements

2.1 User Authentication

The system must:

* Allow users to register with their full name, email address and password.
* Allow registered users to log in using their credentials.
* Store passwords as secure hashes rather than plain text.
* Generate access tokens after successful authentication.
* Validate access tokens before allowing access to protected endpoints.
* Restrict users to their own documents and categories.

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

2.4 Expiry Tracking

The system must support monitoring document expiry dates.

The intended expiry statuses are:

* Active: The document has not reached its expiry date.
* Expiring Soon: The document is approaching its expiry date within a configured warning period.
* Expired: The expiry date has passed.

Documents without an expiry date should not be classified as expired.

The warning period and expiry-status calculation rules must be defined when this functionality is implemented.

2.5 Reminder Management

The system must eventually allow users to:

* Configure reminders before a document expires.
* Store reminder dates.
* Identify reminders that are due.
* Track reminder status.
* Cancel reminders when they are no longer required.

Completed or cancelled reminders must not be processed again.

2.6 Notifications

The system should provide notifications related to important document events.

Required functionality:

* Generate notifications for upcoming or expired documents.
* Associate notifications with the relevant user.
* Allow users to retrieve their notifications.
* Allow users to mark notifications as read.

Email or other external notification delivery can be introduced separately.

2.7 Renewal History

The system must maintain a history of document renewals.

Each renewal record should support:

* Previous expiry date.
* New expiry date.
* Renewal date.
* Additional notes.

Users should eventually be able to retrieve the renewal history associated with their documents.

2.8 Dashboard

The application should provide a dashboard containing useful document statistics.

Planned information includes:

* Total number of documents.
* Active documents.
* Documents approaching expiry.
* Expired documents.
* Recently updated documents.
* Category-wise document summaries.

3. Non-Functional Requirements

3.1 Security

* Passwords must never be stored as plain text.
* Sensitive configuration must be loaded from environment variables.
* Incoming API data must be validated.
* Protected endpoints must validate authentication tokens.
* Users must not be able to access another user’s records.
* Database relationships must enforce appropriate ownership constraints.

3.2 Performance

* Database queries should retrieve only the required records.
* Database indexes should support frequently used queries.
* Pagination should be introduced for large document collections.
* API response times should remain reasonable as the application grows.

3.3 Reliability

* Database transactions should protect write operations.
* Errors should return appropriate HTTP responses.
* Database sessions must be properly closed.
* Important application operations should be logged.
* Automated tests should verify critical functionality.

3.4 Maintainability

* The application should follow a modular structure.
* API routes, schemas, database models and configuration should remain separate.
* Database schema changes should be managed through migrations.
* Reusable business logic should be separated from route handlers as the application grows.
* Automated tests should be maintained alongside new features.

3.5 Data Integrity

* Each document must belong to a valid user.
* Each category must belong to a valid user.
* Document-category relationships must respect user ownership.
* Expiry dates must be later than issue dates when both are present.
* Category names must be unique within the same user’s account.

4. Initial Development Scope

The initial backend development focuses on establishing the application’s core functionality.

The implemented scope includes:

* FastAPI application setup.
* PostgreSQL database integration.
* SQLAlchemy data models.
* User registration and authentication.
* JWT-based access control.
* Document CRUD operations.
* Category CRUD operations.
* User-specific data access.
* Request and response validation.
* Document date validation.
* Automated API testing.

The following features are outside the current implemented scope and will be developed separately:

* Automated expiry-status calculation.
* Scheduled reminder processing.
* Notification generation and delivery.
* Renewal-history API operations.
* Dashboard statistics.
* Frontend interface.
* Document attachment uploads.

5. Current Development Status

5.1 Implemented

Feature	Current status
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
Empty document update validation	Implemented
Empty category update validation	Implemented
Automated API tests	Implemented

Validation gaps: Empty or whitespace-only document names are rejected during updates, but creation does not yet enforce this rule. Category creation also needs explicit non-empty name validation.

5.2 Database Models Available

The following models exist in the database layer:

* User
* Category
* Item
* Reminder
* Notification
* RenewalHistory

The presence of a model does not mean its complete business functionality or API endpoints have been implemented.

5.3 Planned

* Document expiry-status calculation.
* Automated reminder scheduling and processing.
* Notification management.
* Notification delivery.
* Renewal-history operations.
* Dashboard statistics.
* Document filtering and pagination.
* Frontend development.
* Document attachment management.

6. Future Scope

After the core backend functionality is stable, the application can be extended with:

1. Automated expiry monitoring.
2. Configurable reminder schedules.
3. Email notifications.
4. Document renewal tracking.
5. Dashboard and reporting.
6. Advanced search and filtering.
7. Secure document attachments.
8. A responsive frontend interface.
