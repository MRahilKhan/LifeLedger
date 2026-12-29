# LifeLedger – Requirements

## 1. Functional Requirements

### 1.1 User Authentication

- Users can register with their full name, email and password.
- Users can log in using their registered credentials.
- Passwords must be securely hashed before storage.
- Authentication must use secure access tokens.
- Each user can access only their own records and categories.

### 1.2 Document Management

- Users can create new documents.
- Users can view all their own documents.
- Users can update existing documents.
- Users can delete their documents.
- Each document can contain:
  - Name
  - Category
  - Issuer
  - Issue date
  - Expiry date
  - Notes
- Category, issuer, issue date, expiry date and notes are optional.
- Document names cannot be empty or contain only whitespace.
- Expiry date must be later than issue date.
- Empty update requests must be rejected.
- Users cannot assign documents to another user's category.

### 1.3 Category Management

- Users can organize documents into categories.
- Users can create, update and delete categories.
- A category can contain multiple documents.
- Users cannot access or modify another user's categories.

### 1.4 Expiry Tracking

- The system must calculate the status of each document.
- Statuses include:
  - Active
  - Expiring Soon
  - Expired

### 1.5 Reminder Management

- Users can configure reminders before expiry.
- The system must identify upcoming reminders.
- Completed or cancelled reminders should not be triggered again.

### 1.6 Notifications

- Users can view notifications.
- Notifications should indicate upcoming or expired documents.
- Users can mark notifications as read.

### 1.7 Renewal History

- The system must maintain previous renewal information.
- Users can view the renewal history of a document.

### 1.8 Dashboard

- Display total documents.
- Display active documents.
- Display documents expiring soon.
- Display expired documents.
- Display recently updated documents.

## 2. Non-Functional Requirements

### 2.1 Security

- Passwords must never be stored as plain text.
- Sensitive configuration must be stored in environment variables.
- APIs must validate incoming data.
- Users must not access another user's records.
- Authentication tokens must be validated before accessing protected endpoints.

### 2.2 Performance

- Database queries should be optimized.
- Pagination should be supported for large document lists.

### 2.3 Reliability

- Database transactions should protect important operations.
- Errors should be handled properly.
- Important operations should be logged.

### 2.4 Maintainability

- Code should follow a modular structure.
- Business logic should be separated from API routes.
- Database changes should use migrations.
- Automated tests should verify important application functionality.

## 3. Initial Project Scope

The first version will include:

- User registration and authentication.
- Document CRUD operations.
- Category management.
- User-specific data access.
- Input validation.
- Expiry date validation.
- Basic expiry status calculation.
- Basic reminders.
- Dashboard statistics.

Advanced notification delivery and additional features can be introduced later.

## 4. Current Development Status

### Implemented

- User registration.
- User login.
- Password hashing.
- JWT authentication.
- User-specific document access.
- Document creation, retrieval, updating and deletion.
- Category creation, retrieval, updating and deletion.
- Document and category ownership validation.
- Document name validation.
- Empty update request validation.
- Document expiry date validation.
- Automated API tests.

### Planned

- Expiry status calculation.
- Reminder management.
- Notification management.
- Renewal history.
- Dashboard statistics.
- Pagination.
- Advanced notification delivery.
