LifeLedger – API Documentation

1. Introduction

LifeLedger will expose RESTful APIs using FastAPI.

The frontend will communicate with the backend through HTTP requests and JSON responses.

Base URL during local development:

http://127.0.0.1:8000

API prefix:

/api/v1

2. Authentication APIs

Method	Endpoint	Purpose
POST	/api/v1/auth/register	Register a new user
POST	/api/v1/auth/login	Authenticate a user
POST	/api/v1/auth/logout	Log out a user
GET	/api/v1/auth/me	Get current user details

3. Category APIs

Method	Endpoint	Purpose
POST	/api/v1/categories	Create a category
GET	/api/v1/categories	Get all user categories
GET	/api/v1/categories/{id}	Get a specific category
PUT	/api/v1/categories/{id}	Update a category
DELETE	/api/v1/categories/{id}	Delete a category

4. Item APIs

Method	Endpoint	Purpose
POST	/api/v1/items	Create a new item
GET	/api/v1/items	Get all user items
GET	/api/v1/items/{id}	Get a specific item
PUT	/api/v1/items/{id}	Update an item
DELETE	/api/v1/items/{id}	Delete an item

5. Reminder APIs

Method	Endpoint	Purpose
POST	/api/v1/reminders	Create a reminder
GET	/api/v1/reminders	Get all reminders
GET	/api/v1/reminders/{id}	Get a specific reminder
PATCH	/api/v1/reminders/{id}	Update reminder status
DELETE	/api/v1/reminders/{id}	Delete a reminder

6. Notification APIs

Method	Endpoint	Purpose
GET	/api/v1/notifications	Get user notifications
PATCH	/api/v1/notifications/{id}/read	Mark notification as read
PATCH	/api/v1/notifications/read-all	Mark all as read

7. Dashboard API

Method	Endpoint	Purpose
GET	/api/v1/dashboard	Get dashboard statistics

8. Renewal History API

Method	Endpoint	Purpose
GET	/api/v1/items/{id}/renewals	Get item renewal history
POST	/api/v1/items/{id}/renewals	Record a renewal

9. HTTP Status Codes

Status Code	Meaning
200	Request successful
201	Resource created
204	Request successful, no response body
400	Bad request
401	Authentication required
403	Access forbidden
404	Resource not found
422	Validation error
500	Internal server error

10. API Security

* Protected endpoints must require authentication.
* Users can access only their own resources.
* Incoming request data must be validated.
* Passwords must never be returned in API responses.
* Sensitive information must not appear in error messages.

11. API Testing

We will use Postman and FastAPI Swagger UI to test APIs.

Swagger documentation will be available at:

http://127.0.0.1:8000/docs

12. API Development Approach

APIs will be developed module by module.

Each API will be tested independently before integration with the frontend.
