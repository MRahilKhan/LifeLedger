LifeLedger – Project Overview

1. Project Introduction

LifeLedger is a personal document and expiry management application developed using Python, FastAPI and PostgreSQL.

The application provides a central place for users to organise important personal documents, store their details and maintain their expiry information.

Examples of records that can be managed include identity documents, insurance policies, vehicle documents, subscriptions, warranties and rental agreements.

The current backend provides user authentication, document management and category management through REST APIs. Expiry reminders, notifications and other supporting features are planned for future development.

2. Problem Statement

People often manage several important documents and services, each with different issue dates, expiry dates and renewal requirements.

Keeping this information in separate files, applications or manual notes can make it difficult to maintain an organised record of everything.

Important renewal dates can also be overlooked when there is no central system for tracking them.

LifeLedger aims to address this problem by providing a centralised application for storing personal document information and, in future versions, supporting expiry monitoring and renewal reminders.

3. Project Objectives

The main objectives are:

* Provide secure user registration and login.
* Allow users to manage their personal document records.
* Organise documents using user-specific categories.
* Store document issuer, issue date, expiry date and additional notes.
* Keep each user’s documents and categories separate.
* Build a foundation for automated expiry monitoring.
* Introduce reminder and notification functionality.
* Maintain document renewal history.
* Provide a dashboard for viewing document statistics and expiry information.

The first five objectives are supported by the current backend implementation. The remaining objectives describe planned functionality.

4. Technology Stack

Technology	Purpose	Status
Python	Backend programming	In use
FastAPI	REST API development	In use
PostgreSQL	Relational database	In use
SQLAlchemy	Database ORM and queries	In use
Pydantic	Request validation and response schemas	In use
PyJWT	JWT authentication	In use
pwdlib	Password hashing and verification	In use
Alembic	Database migration management	Dependency included; workflow to be verified
Pytest	Automated testing	In use
HTTPX	API testing client	In use
Git	Version control	In use
HTML, CSS and Bootstrap	Planned frontend	Planned
JavaScript	Planned frontend interactions	Planned
APScheduler	Planned background scheduling	Planned

5. Main Application Modules

5.1 Authentication Management

Handles user registration, login and authenticated profile retrieval.

Current functionality:

* Register a new user.
* Check for an existing email address.
* Hash passwords before storing them.
* Verify credentials during login.
* Generate JWT access tokens.
* Retrieve the authenticated user’s profile.

5.2 User Management

Stores user account information and associates application records with their respective owners.

Current user information includes:

* Full name
* Email address
* Password hash
* Account creation and update timestamps

User-specific data access is enforced through authenticated API operations and database relationships.

5.3 Document Management

Allows authenticated users to manage their personal document records.

Current functionality:

* Create a document.
* Retrieve the user’s documents.
* Update document information.
* Delete a document.
* Associate a document with a category.
* Store issuer, issue date, expiry date and notes.
* Validate expiry dates against issue dates.

5.4 Category Management

Allows users to organise documents into categories.

Current functionality:

* Create categories.
* Retrieve existing categories.
* Update category details.
* Delete categories.
* Prevent duplicate category names for the same user.

Categories are user-specific and cannot be shared between accounts.

5.5 Expiry Tracking

The current document model supports storing issue dates and expiry dates.

The API also validates the relationship between these dates when creating or updating documents.

Automated expiry checks, upcoming-expiry summaries and expiry-based alerts are planned features.

5.6 Reminder Management

A reminder database model is available to store reminder dates and statuses.

The reminder scheduling and processing workflow has not yet been implemented.

5.7 Notification Management

A notification database model is available to store user-specific notification records.

Notification generation, delivery and read-status management through API endpoints are planned.

5.8 Renewal History

A renewal-history database model is available to store previous and new expiry dates, renewal dates and notes.

The application does not yet provide complete renewal-history operations through its API.

5.9 Dashboard and Reporting

A dashboard is planned for a future version.

The intended functionality includes:

* Total document count.
* Documents approaching expiry.
* Expired documents.
* Category-wise document summaries.
* Renewal and notification information.

6. Current Project Scope

The current development scope focuses on building a reliable backend and establishing the core data structure.

Implemented:

* FastAPI application setup.
* PostgreSQL database connection.
* SQLAlchemy models.
* User registration and authentication.
* JWT-based protected endpoints.
* Document CRUD operations.
* Category CRUD operations.
* User-level data isolation.
* Request and response validation.
* Automated API tests.

Not yet implemented:

* Automated expiry monitoring.
* Scheduled reminders.
* Notification delivery.
* Renewal-history API operations.
* Dashboard functionality.
* Frontend interface.
* Document attachment uploads.

7. Expected Outcome

The intended final outcome is a web application where registered users can manage important personal records from one place.

Users should be able to organise documents, review expiry information, receive timely renewal reminders and maintain a record of renewals.

The current backend establishes the authentication, document management, category management and database foundation required to build these additional features.