LifeLedger API Documentation

1. Introduction

LifeLedger is a Personal Document and Expiry Management System built using Python, FastAPI and PostgreSQL.

This document describes the API endpoints currently implemented in the backend.

Base URL

http://127.0.0.1:8000

API Information

Property	Details
Framework	FastAPI
Database	PostgreSQL
ORM	SQLAlchemy
Authentication	JWT Bearer Token
Request/Response Format	JSON
Interactive API Documentation	/docs

Important: The current application does not use an /api/v1 prefix.

⸻

2. Authentication APIs

Authentication allows users to register, log in and access their own profile.

2.1 Register User

* Method: POST
* Endpoint: /auth/register
* Authentication: Not required
* Success Status: 201 Created

Request Body:

{
  "full_name": "Rahul Khan",
  "email": "rahul@example.com",
  "password": "SecurePassword123"
}

Validation Rules:

* Full name: Minimum 2 and maximum 100 characters.
* Email: Must be a valid email address.
* Password: Minimum 8 characters.

Success Response:

{
  "id": 1,
  "full_name": "Rahul Khan",
  "email": "rahul@example.com"
}

Possible Errors:

* 409 Conflict – Email already registered.
* 422 Unprocessable Entity – Invalid request data.

2.2 Login User

* Method: POST
* Endpoint: /auth/login
* Authentication: Not required
* Success Status: 200 OK

Request Body:

{
  "email": "rahul@example.com",
  "password": "SecurePassword123"
}

Success Response:

{
  "access_token": "YOUR_ACCESS_TOKEN",
  "token_type": "bearer"
}

Possible Errors:

* 401 Unauthorized – Invalid email or password.
* 422 Unprocessable Entity – Invalid request data.

2.3 Get Current User Profile

* Method: GET
* Endpoint: /auth/me
* Authentication: Required
* Success Status: 200 OK

Success Response:

{
  "id": 1,
  "full_name": "Rahul Khan",
  "email": "rahul@example.com"
}

Possible Error:

* 401 Unauthorized – Invalid or expired token, or user not found.

⸻

3. JWT Authentication

LifeLedger uses JWT Bearer Authentication to protect user-specific endpoints.

Include the following HTTP header in protected API requests:

Authorization: Bearer YOUR_ACCESS_TOKEN

The backend validates:

* JWT signature using the application’s secret key.
* The configured signing algorithm.
* The required exp and sub claims.
* The user ID contained in the token.
* Whether the user exists in the database.

Invalid or expired tokens return 401 Unauthorized.

Passwords are hashed before being stored in the database and are never included in user API responses.





⸻

4. Category Management APIs

Categories help users organize their documents into groups.

Each category belongs to the user who created it.

4.1 Create Category

* Method: POST
* Endpoint: /categories
* Authentication: Required
* Success Status: 201 Created

Request Body:

{
  "name": "Personal Documents",
  "description": "My personal identity documents"
}

Success Response:

{
  "id": 1,
  "user_id": 1,
  "name": "Personal Documents",
  "description": "My personal identity documents",
  "created_at": "2026-12-29T10:00:00"
}

Possible Errors:

* 409 Conflict – Category already exists for the user.
* 401 Unauthorized – Authentication failed.
* 422 Unprocessable Entity – Invalid request data.

4.2 Get All Categories

* Method: GET
* Endpoint: /categories
* Authentication: Required
* Success Status: 200 OK

Returns only categories belonging to the authenticated user.

Success Response:

[
  {
    "id": 1,
    "user_id": 1,
    "name": "Personal Documents",
    "description": "My personal identity documents",
    "created_at": "2026-12-29T10:00:00"
  }
]

4.3 Update Category

* Method: PATCH
* Endpoint: /categories/{category_id}
* Authentication: Required
* Success Status: 200 OK

Request Body:

{
  "name": "Identity Documents",
  "description": "Updated category description"
}

Only the fields provided in the request are updated.

Success Response:

Returns the updated category object.

Possible Errors:

* 400 Bad Request – No fields provided for update.
* 404 Not Found – Category not found for the current user.
* 409 Conflict – Category name already exists for the user.
* 422 Unprocessable Entity – Category name cannot be empty.

4.4 Delete Category

* Method: DELETE
* Endpoint: /categories/{category_id}
* Authentication: Required
* Success Status: 200 OK

Success Response:

{
  "message": "Category deleted successfully",
  "deleted_category_id": 1
}

Possible Error:

* 404 Not Found – Category not found for the current user.

⸻

5. Document Management APIs

Documents store information about important personal records such as passports, insurance policies, certificates and other documents.

Each document belongs to a specific user and can optionally be associated with one of that user’s categories.

5.1 Create Document

* Method: POST
* Endpoint: /documents
* Authentication: Required
* Success Status: 200 OK

Request Body:

{
  "name": "Passport",
  "category_id": 1,
  "issuer": "Government of India",
  "issue_date": "2024-01-15",
  "expiry_date": "2034-01-14",
  "notes": "Personal passport"
}

Request Fields:

Field	Required	Description
name	Yes	Document name
category_id	No	Existing category belonging to the user
issuer	No	Document issuing authority
issue_date	No	Document issue date
expiry_date	No	Document expiry date
notes	No	Additional information

Success Response:

{
  "message": "Document created successfully",
  "document": {
    "id": 1,
    "user_id": 1,
    "category_id": 1,
    "name": "Passport",
    "issuer": "Government of India",
    "issue_date": "2024-01-15",
    "expiry_date": "2034-01-14",
    "notes": "Personal passport",
    "created_at": "2026-12-29T10:00:00",
    "updated_at": "2026-12-29T10:00:00"
  }
}

Possible Errors:

* 401 Unauthorized – Authentication failed.
* 404 Not Found – Category not found for the current user.
* 422 Unprocessable Entity – Invalid request data or expiry date not after issue date.

5.2 Get All Documents

* Method: GET
* Endpoint: /items
* Authentication: Required
* Success Status: 200 OK

Returns only documents belonging to the authenticated user.

Success Response:

[
  {
    "id": 1,
    "user_id": 1,
    "category_id": 1,
    "name": "Passport",
    "issuer": "Government of India",
    "issue_date": "2024-01-15",
    "expiry_date": "2034-01-14",
    "notes": "Personal passport",
    "created_at": "2026-12-29T10:00:00",
    "updated_at": "2026-12-29T10:00:00"
  }
]

5.3 Update Document

* Method: PATCH
* Endpoint: /documents/{item_id}
* Authentication: Required
* Success Status: 200 OK

Request Body:

{
  "name": "Updated Passport",
  "issuer": "Government of India"
}

Only the fields provided in the request are updated.

Update Validations:

* An empty update request is rejected.
* Document name cannot be empty or contain only whitespace.
* The selected category must belong to the authenticated user.
* Expiry date must be later than the issue date.

Success Response:

Returns a success message and the updated document object.

Possible Errors:

* 400 Bad Request – No fields provided for update.
* 401 Unauthorized – Authentication failed.
* 404 Not Found – Document or category not found for the current user.
* 422 Unprocessable Entity – Empty document name or invalid date combination.

5.4 Delete Document

* Method: DELETE
* Endpoint: /documents/{item_id}
* Authentication: Required
* Success Status: 200 OK

Success Response:

{
  "message": "Document deleted successfully",
  "deleted_document_id": 1
}

Possible Error:

* 404 Not Found – Document not found for the current user.

⸻

Paste it at the bottom and save with `Cmd + S`.
Then we'll add the application endpoints, HTTP status codes and testing information.

6. General Application Endpoints

6.1 Home Endpoint

* Method: GET
* Endpoint: /
* Authentication: Not required
* Success Status: 200 OK

Success Response:

{
  "message": "Welcome to LifeLedger!",
  "status": "Running successfully"
}

6.2 Database Connection Check

* Method: GET
* Endpoint: /db-check
* Authentication: Not required
* Success Status: 200 OK

This endpoint checks whether the application can successfully execute a query against PostgreSQL.

Success Response:

{
  "message": "Database connected successfully!",
  "database_test": 1
}

⸻

7. HTTP Status Codes

Status Code	Meaning
200	Request successful
201	Resource created successfully
400	Bad request
401	Authentication failed
404	Resource not found
409	Resource conflict
422	Request validation failed

⸻

8. Security

LifeLedger implements the following security measures:

* Passwords are hashed before being stored.
* JWT Bearer Authentication protects user-specific endpoints.
* JWT tokens are validated before accessing protected resources.
* Users can access only their own documents and categories.
* Category ownership is checked before associating categories with documents.
* Sensitive configuration values are stored in environment variables.
* Password hashes are never returned in API responses.

⸻

9. API Testing

The APIs can be tested using:

FastAPI Swagger UI

http://127.0.0.1:8000/docs

Postman

Postman can be used to send HTTP requests and verify API responses.

Automated Testing

Pytest is used to test API functionality, validation rules, authentication and user ownership.

For protected endpoints:

1. Register a user.
2. Log in using the registered credentials.
3. Copy the returned access token.
4. Select Bearer Token authentication in Swagger UI or Postman.
5. Enter the access token.
6. Execute the protected API request.

⸻

10. Planned API Features

The following features are planned but are not currently implemented:

* Individual document retrieval.
* Individual category retrieval.
* Dashboard statistics.
* Document expiry status tracking.
* Expiry reminders and notifications.
* Document renewal history.
* Logout endpoint.
* Pagination and advanced filtering.

These endpoints will be documented after their implementation and testing.

⸻

11. Development Approach

API development follows a module-based approach.

Each feature is developed and tested independently before integration with other application components.

The development process includes:

1. Define API requirements.
2. Implement backend routes and schemas.
3. Validate request and response data.
4. Test API functionality using Pytest.
5. Update technical documentation.
6. Verify the implementation before committing changes.