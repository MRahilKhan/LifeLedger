LifeLedger – System Architecture

1. Architecture Overview

LifeLedger will follow a layered architecture.

Each layer will have a specific responsibility. This makes the application easier to develop, test, maintain and extend.

2. Application Layers

2.1 Frontend Layer

Technology: HTML, CSS, Bootstrap and JavaScript.

Responsibilities:

* Display application pages.
* Collect user input.
* Send HTTP requests to backend APIs.
* Display API responses.
* Show validation errors and notifications.

2.2 API Layer

Technology: FastAPI.

Responsibilities:

* Handle incoming HTTP requests.
* Define API endpoints.
* Validate request data.
* Authenticate users.
* Return appropriate HTTP responses.

2.3 Service Layer

Technology: Python.

Responsibilities:

* Implement business logic.
* Calculate document expiry status.
* Manage reminder rules.
* Process renewal operations.
* Calculate dashboard statistics.

2.4 Database Layer

Technology: PostgreSQL and SQLAlchemy.

Responsibilities:

* Store application data.
* Manage database relationships.
* Execute database queries.
* Maintain data consistency.
* Handle database transactions.

2.5 Background Task Layer

Technology: APScheduler (planned).

Responsibilities:

* Check upcoming expiry dates.
* Identify reminders that need processing.
* Generate notifications.

3. High-Level Data Flow

The application will process requests in the following sequence:

1. User interacts with the frontend.
2. Frontend sends an HTTP request.
3. FastAPI receives the request.
4. Pydantic validates the incoming data.
5. API layer calls the appropriate service.
6. Service layer executes business logic.
7. SQLAlchemy communicates with PostgreSQL.
8. PostgreSQL returns the requested data.
9. Service layer processes the result.
10. FastAPI returns an HTTP response.
11. Frontend displays the result to the user.

4. Main Application Components

Component	Responsibility
Authentication	User registration and login
Users	User account management
Categories	Record categorization
Items	Document and record management
Expiry Service	Expiry status calculation
Reminders	Reminder scheduling
Notifications	Notification management
Renewal History	Tracking renewals
Dashboard	Displaying statistics

5. Security Architecture

* Authentication will use secure token-based authentication.
* Passwords will be hashed.
* Database credentials will be stored in environment variables.
* Protected APIs will require authentication.
* Database queries will enforce user ownership.
* Input data will be validated before processing.

6. Architecture Principles

* Keep API routes separate from business logic.
* Keep database operations organized.
* Reuse common functions where appropriate.
* Avoid unnecessary code duplication.
* Follow separation of concerns.
* Make components independently testable.

7. Future Improvements

Possible future improvements include:

* Email notifications.
* File attachments.
* Cloud document storage.
* Advanced search and filtering.
* Mobile-friendly interface.
* More advanced background processing.