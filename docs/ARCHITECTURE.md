LifeLedger – System Architecture

1. Architecture Overview

LifeLedger is a personal document and expiry management application built with Python, FastAPI and PostgreSQL.

The backend is organised into separate modules for HTTP endpoints, request and response schemas, authentication, database access, data models, background processing and email services.

This structure keeps responsibilities separate and makes individual components easier to maintain and test.

The current backend architecture includes:

* FastAPI application and REST endpoints.
* Pydantic request and response schemas.
* JWT-based authentication.
* SQLAlchemy database access.
* PostgreSQL data storage.
* Automatic document reminder generation.
* SMTP-based email delivery.
* In-app notification creation.
* APScheduler background processing.
* Automated API tests using Pytest.

Implementation Status

Component	Status
FastAPI application	Implemented
User registration and login	Implemented
JWT authentication	Implemented
Document CRUD operations	Implemented
Category CRUD operations	Implemented
PostgreSQL database models	Implemented
Automatic reminder generation	Implemented
Reminder rescheduling and cancellation	Implemented
Reminder processing	Implemented
SMTP email service	Implemented
In-app notification creation	Implemented
APScheduler integration	Implemented
Notification retrieval and management APIs  Implemented
Renewal-history operations	Planned
Frontend interface	Planned
Dashboard functionality	Planned

The reminder, notification and renewal-history database models are implemented. Automatic reminder generation, processing, notification creation and notification management APIs are implemented. Renewal-history API workflows remain planned.

⸻

2. Application Components

2.1 API Layer

Technology: FastAPI
Location: app/api/routes/

The API layer exposes HTTP endpoints and handles requests from API clients.

Current route modules:

Module	Responsibility
auth.py	User registration, login and profile retrieval
categories.py	Category creation, retrieval, updating and deletion
notifications.py     Notification retrieval, unread count and read-status management
documents.py	Document creation, retrieval, updating and deletion

Responsibilities:

* Define HTTP endpoints and their methods.
* Receive and process incoming requests.
* Apply authentication dependencies to protected endpoints.
* Execute application and database operations.
* Generate and reschedule document reminders through the reminder service.
* Return structured responses and appropriate HTTP status codes.

2.2 Schema and Validation Layer

Technology: Pydantic
Location: app/schemas/

The schema layer defines the structure of API input and output data.

Current schema modules:

* user.py
* category.py
* document.py
* notification.py

Responsibilities:

* Validate incoming request data and data types.
* Define required and optional fields.
* Validate email formats and document date relationships.
* Define response structures.
* Prevent internal fields, such as password hashes, from being included in public user responses.

2.3 Authentication and Security

Technologies: PyJWT and pwdlib
Location: app/core/

Main modules:

* config.py
* security.py

Authentication is implemented using JWT Bearer tokens.

The security module handles password hashing, password verification and access-token generation. Authentication dependencies validate tokens and retrieve the corresponding user from the database.

Current authentication configuration:

Property	Configuration
Authentication method	JWT Bearer
Signing algorithm	HS256
Token lifetime	30 minutes
Secret key	Environment variable
Password hashing	pwdlib

The secret key is loaded from the local environment configuration and is not stored directly in the application source code.

The configuration module also loads SMTP settings used by the email service.

2.4 Database Access Layer

Technology: SQLAlchemy
Location: app/database/

Main modules:

* connection.py
* dependencies.py

This layer manages the application’s connection to PostgreSQL and provides database sessions to API endpoints and background jobs.

Responsibilities:

* Initialise the SQLAlchemy database engine.
* Configure database session creation.
* Provide sessions through the get_db() dependency.
* Close database sessions after request processing.
* Provide the get_current_user() dependency for protected endpoints.

API requests use the get_db() dependency.

Background reminder jobs create their own independent sessions using SessionLocal. These sessions are closed after job execution.

2.5 Data Model Layer

Technology: SQLAlchemy ORM
Location: app/models/

The model layer defines the database tables, columns, relationships and constraints.

Model	Database table	Purpose
User	users	Stores user account information
Category	categories	Stores user-specific document categories
Item	items	Stores document information
Reminder	reminders	Stores reminder scheduling records
Notification	notifications	Stores user notification records
RenewalHistory	renewal_history	Stores document renewal records

The application currently uses User, Category and Item models in its API operations.

Reminder and Notification models are used by the automatic reminder processing workflow. Notification records are also accessed through authenticated notification API endpoints.

RenewalHistory is currently available at the database-model level.

2.6 Database Layer

Technology: PostgreSQL

PostgreSQL provides persistent storage for application data.

The database is responsible for:

* Storing user accounts.
* Storing categories and documents.
* Maintaining foreign key relationships.
* Enforcing unique and check constraints.
* Maintaining data consistency.
* Supporting application queries and updates.
* Storing reminder scheduling records.
* Storing in-app notification records.

Database-level constraints provide an additional layer of protection beyond API validation.

⸻

3. Request and Database Flow

3.1 API Request Flow

A typical API request follows this process:

1. An API client sends an HTTP request to the FastAPI application.
2. FastAPI identifies the matching endpoint.
3. Request data is validated against the endpoint’s Pydantic schema.
4. Authentication dependencies validate the JWT for protected endpoints.
5. The endpoint executes the required application logic.
6. SQLAlchemy performs the required database operation.
7. PostgreSQL processes the query or update.
8. The endpoint returns the result.
9. FastAPI serialises the response using the configured response schema.
10. The client receives the HTTP response.

Authentication and request validation are handled by FastAPI as part of endpoint processing. Their execution order can depend on the endpoint’s dependencies and request parameters.

3.2 Simplified Backend Flow

API Client
    |
    v
FastAPI Application
    |
    v
API Routes
    |
    +-------------------+
    |                   |
    v                   v
Pydantic Schema    JWT Authentication
    |                   |
    +---------+---------+
              |
              v
          Route Logic
              |
              v
         SQLAlchemy ORM
              |
              v
      PostgreSQL Database
              |
              v
          API Response
              |
              v
           API Client

3.3 Database Session Flow

The database engine and session factory are configured in:

app/database/connection.py

The get_db() dependency is defined in:

app/database/dependencies.py

The API database session lifecycle is:

1. Create a SQLAlchemy session.
2. Provide the session to the endpoint.
3. Execute database queries or modifications.
4. Commit successful write operations.
5. Refresh database objects when updated values are needed.
6. Close the session after request processing.

Background jobs use a separate session created through SessionLocal.

⸻

4. Authentication Flow

LifeLedger uses JWT Bearer authentication to protect endpoints that access user-specific information.

4.1 User Registration

The registration process works as follows:

1. The client submits the user’s full name, email and password.
2. Pydantic validates the registration data.
3. The application checks whether the email address is already registered.
4. The password is hashed using pwdlib.
5. The new user record is stored in PostgreSQL.
6. The API returns the user’s public information.

The password hash is stored in the database but is not included in the registration response.

4.2 User Login

The login process works as follows:

1. The client submits an email address and password.
2. The application searches for the user by email.
3. The submitted password is verified against the stored password hash.
4. If the credentials are valid, the application generates a JWT access token.
5. The token contains the user’s ID in the sub claim and an expiration time in the exp claim.
6. The API returns the access token and token type.

Invalid login credentials return an HTTP 401 response.

4.3 Protected API Requests

Protected endpoints require an access token in the HTTP Authorization header.

Example:

Authorization: Bearer YOUR_ACCESS_TOKEN

The authentication dependency performs these checks:

1. Extracts the token using FastAPI’s HTTPBearer security dependency.
2. Validates the token signature.
3. Checks the required exp and sub claims.
4. Checks that the user ID in sub is valid.
5. Retrieves the corresponding user from PostgreSQL.
6. Passes the authenticated user to the endpoint.

Requests containing invalid or expired tokens return HTTP 401 Unauthorized.

⸻

5. Database Relationships

The database is designed to keep document and category records associated with their respective users.

5.1 User and Category

* One user can create multiple categories.
* Each category belongs to one user.
* Categories are isolated between users.
* Category names must be unique for each user.

Relationship: One-to-Many

users.id
   |
   +---- categories.user_id

5.2 User and Document

* One user can create multiple documents.
* Each document belongs to one user.
* Document queries are filtered using the authenticated user’s ID.

Relationship: One-to-Many

users.id
   |
   +---- items.user_id

5.3 Category and Document

* One category can contain multiple documents.
* A document can belong to one category or have no category.
* The application checks category ownership before assigning a category to a document.
* The database uses a composite foreign key involving user_id and category_id to enforce the relationship.

Relationship: One-to-Many

categories.user_id + categories.id
                |
                v
        items.user_id + items.category_id

When a category is deleted, its associated documents are retained and their category_id values are set to NULL.

5.4 Document and Reminder

* One document can have multiple reminder records.
* Each reminder belongs to one document.
* Reminder records store their scheduled date and processing status.
* Deleting a document also deletes its associated reminders.
* Pending reminders can be cancelled when the document expiry date changes.

Relationship: One-to-Many

items.id
   |
   +---- reminders.item_id

Reminder statuses:

* pending
* sent
* cancelled

5.5 User and Notification

* One user can have multiple notifications.
* Each notification belongs to one user.
* A notification can optionally reference a document.
* The composite foreign key ensures that a referenced document belongs to the same user.

Relationships:

users.id
   |
   +---- notifications.user_id
items.user_id + items.id
            |
            v
notifications.user_id + notifications.item_id

If a referenced document is deleted, the notification is retained and its item_id is set to NULL.

5.6 Document and Renewal History

* One document can have multiple renewal-history records.
* Each renewal-history record belongs to one document.
* Deleting a document also deletes its associated renewal-history records.

Relationship: One-to-Many

items.id
   |
   +---- renewal_history.item_id

Renewal-history API operations have not yet been implemented.

⸻

6. Automatic Reminder Architecture

The automatic reminder system handles reminder generation, scheduling, email delivery and in-app notification creation.

6.1 Reminder Generation Flow

When a user creates a document with an expiry date, the application automatically generates three reminder records.

Reminder schedule:

Reminder	Scheduled Time
30 days before expiry	9:00 AM IST
7 days before expiry	9:00 AM IST
1 day before expiry	9:00 AM IST

The reminder generation logic is implemented in:

app/services/reminder_service.py

Function:

generate_document_reminders()

The function:

1. Checks whether the document has an expiry date.
2. Calculates the three reminder dates.
3. Skips past reminder dates.
4. Creates reminder records with pending status.
5. Adds the records to the current database transaction.

Documents without expiry dates do not generate reminders.

6.2 Reminder Rescheduling Flow

When a document’s expiry date changes:

1. Retrieve existing pending reminders.
2. Mark those reminders as cancelled.
3. Generate new reminders using the updated expiry date.
4. Save the document and reminder changes through the database transaction.

Previously sent reminders are preserved.

When the expiry date is removed, pending reminders are cancelled without generating new reminders.

Function:

reschedule_document_reminders()

6.3 Reminder Processing Flow

The processing logic is implemented in:

app/services/reminder_service.py

Function:

process_due_reminders()

Processing sequence:

APScheduler
     |
     v
Reminder Processing
     |
     v
Fetch Due Pending Reminders
     |
     v
Fetch Document and User Details
     |
     v
Send Reminder Email
     |
     +-----------------------+
     |                       |
     v                       v
Email Successful        Email Failed
     |                       |
     v                       v
Create Notification    Keep Reminder Pending
     |
     v
Mark Reminder as Sent
     |
     v
Commit Database Changes

Only reminders whose scheduled time has arrived are processed.

6.4 Email Service

Technology: Python SMTP and EmailMessage

Location:

app/services/email_service.py

Function:

send_reminder_email()

Responsibilities:

* Create an email message.
* Configure sender and recipient details.
* Establish an SMTP connection.
* Enable TLS encryption.
* Authenticate with the configured email server.
* Send the reminder email.

Email configuration is loaded through environment variables.

Configuration settings:

* SMTP_HOST
* SMTP_PORT
* SMTP_USERNAME
* SMTP_PASSWORD
* SMTP_FROM_EMAIL

Gmail SMTP is configured as the initial email provider.

The email is sent to the registered user’s email address stored in the users table.

6.5 In-App Notification Creation

After successful email delivery, the reminder processing service creates a notification record.

The notification contains:

* User ID.
* Associated document ID.
* Notification message.
* Read/unread status.
* Creation timestamp.

New notifications are initially marked as unread.

The notification is stored in the notifications table.

Notification retrieval and management APIs are implemented through the notifications route module.

6.6 Background Scheduler

Technology: APScheduler 3.x

Location:

app/services/scheduler_service.py

The application uses APScheduler’s BackgroundScheduler to execute reminder processing automatically.

Scheduler configuration:

Property	Configuration
Scheduler	BackgroundScheduler
Timezone	Asia/Kolkata
Execution interval	Every 5 minutes
Job	run_reminder_job
Maximum concurrent instances	1

The scheduler performs the following operations:

1. Starts with the FastAPI application.
2. Executes the reminder processing job every five minutes.
3. Creates an independent SQLAlchemy database session.
4. Calls process_due_reminders().
5. Rolls back the session if an unexpected processing error occurs.
6. Closes the database session after execution.
7. Stops when the FastAPI application shuts down.

The scheduler lifecycle is managed through FastAPI lifespan in:

app/main.py

The application currently uses a single Uvicorn worker to avoid multiple scheduler instances processing the same reminders.

6.7 Reminder System Limitations

Current implementation limitations:

* The application must remain running for background reminder processing.
* Actual Gmail SMTP delivery has not yet been independently verified.
* Exactly-once email delivery is not guaranteed if email succeeds but the subsequent database transaction fails.
* Email retries currently occur through subsequent scheduler executions when reminders remain pending.
* Notification pagination and deletion endpoints are not currently implemented.

⸻

7. Project Directory Structure

The current backend project is organised as follows:

LifeLedger/
|
+-- app/
|   |
|   +-- api/
|   |   +-- routes/
|   |       +-- auth.py
|   |       +-- categories.py
|   |       +-- notifications.py
|   |       +-- documents.py
|   |
|   +-- core/
|   |   +-- config.py
|   |   +-- security.py
|   |
|   +-- database/
|   |   +-- connection.py
|   |   +-- dependencies.py
|   |
|   +-- models/
|   |   +-- user.py
|   |   +-- category.py
|   |   +-- item.py
|   |   +-- reminder.py
|   |   +-- notification.py
|   |   +-- renewal_history.py
|   |
|   +-- schemas/
|   |   +-- user.py
|   |   +-- category.py
|   |   +-- document.py
|   |
|   +-- services/
|   |   +-- __init__.py
|   |   +-- email_service.py
|   |   +-- reminder_service.py
|   |   +-- scheduler_service.py
|   |
|   +-- main.py
|
+-- alembic/
+-- docs/
+-- tests/
+-- .env.example
+-- .gitignore
+-- README.md
+-- requirements.txt

Directory Responsibilities

Directory	Responsibility
app/api/routes/	HTTP endpoint definitions
app/core/	Application configuration and security
app/database/	Database connection and session management
app/models/	SQLAlchemy database models
app/schemas/	Pydantic request and response schemas
app/services/	Business logic, email delivery and background processing
alembic/	Database migration management
docs/	Project and technical documentation
tests/	Automated tests

⸻

8. Architecture and Security Principles

Separation of Responsibilities

API routes, schemas, authentication, database access, data models and service logic are maintained in separate modules.

This keeps the code organised and makes individual components easier to test and maintain.

User Data Isolation

Documents and categories are associated with a user through their user_id.

Protected endpoints use the authenticated user’s identity when retrieving or modifying records.

Reminder processing also retrieves the registered user’s email through the associated document ownership relationship.

Database Integrity

PostgreSQL constraints enforce important data relationships and validation rules.

Current examples include:

* Unique email addresses.
* Unique category names per user.
* Foreign key constraints between related tables.
* Valid document expiry-date relationships.
* Valid reminder statuses.
* Valid renewal expiry-date relationships.

Secure Authentication

* Passwords are hashed before storage.
* JWT tokens are signed using a secret key.
* Protected endpoints require Bearer authentication.
* Access tokens expire after 30 minutes.
* Sensitive configuration is loaded from environment variables.

Secure Email Configuration

* SMTP credentials are stored in local environment variables.
* Actual email credentials are excluded from .env.example.
* SMTP connections use TLS encryption.
* Credentials are not hardcoded in the email service.

Automated Testing

Pytest is used to verify application behaviour, including:

* Authentication.
* API operations.
* Validation.
* Database access.
* Reminder generation.
* Reminder processing.
* Email failure handling.
* Notification creation.

⸻

9. Planned Architecture Improvements

The following components are potential extensions to the current backend.

1. Notification API improvements: Consider adding pagination and notification deletion support.
2. Renewal History: Implement document renewal operations and renewal-history tracking.
3. Frontend: Develop a user interface for managing documents and categories.
4. Dashboard: Provide document statistics and upcoming expiry summaries.
5. File Storage: Add secure document attachment support.
6. Advanced Search: Add filtering, sorting and pagination for document records.
7. Reliable Email Processing: Improve retry handling and duplicate-email prevention.
8. Production Scheduler: Consider a separate scheduler process when deploying with multiple application workers.
