LifeLedger – Database Design

1. Database Overview

LifeLedger uses PostgreSQL to store user accounts, document records, categories and supporting information.

SQLAlchemy ORM is used to define database tables and execute database operations.

The current database contains six SQLAlchemy models:

Table	Purpose
users	User account information
categories	Categories created by users
items	Personal documents and records
reminders	Reminder schedules associated with documents
notifications	Notifications associated with users
renewal_history	Previous and updated document expiry information

The user, category and item tables support the currently implemented API functionality. Reminder, notification and renewal history models are defined, but their complete application workflows have not yet been implemented.

⸻

2. Table Definitions

2.1 Users

Model: app/models/user.py
Table: users

Stores registered user account information.

Column	PostgreSQL Type	Constraints
id	BIGINT	Primary Key, Identity
full_name	VARCHAR(100)	NOT NULL
email	VARCHAR(255)	UNIQUE, NOT NULL
password_hash	TEXT	NOT NULL
created_at	TIMESTAMPTZ	Default CURRENT_TIMESTAMP
updated_at	TIMESTAMPTZ	Default CURRENT_TIMESTAMP

Important constraints:

* id is generated automatically.
* Email addresses must be unique.
* Passwords are stored as hashes.
* created_at and updated_at receive database-generated timestamps when a record is inserted.

2.2 Categories

Model: app/models/category.py
Table: categories

Stores categories created by individual users.

Column	PostgreSQL Type	Constraints
id	BIGINT	Primary Key, Identity
user_id	BIGINT	NOT NULL, Foreign Key
name	VARCHAR(80)	NOT NULL
description	TEXT	NULL
created_at	TIMESTAMPTZ	Default CURRENT_TIMESTAMP

Foreign key:

user_id references users.id.

Unique constraints:

* (user_id, name)
* (user_id, id)

The first constraint prevents a user from creating duplicate category names.

The second provides a unique composite key that can be referenced by the document table.

Relationship:

One user can create multiple categories. Each category belongs to one user.

2.3 Items

Model: app/models/item.py
Table: items

Stores personal documents and records.

Column	PostgreSQL Type	Constraints
id	BIGINT	Primary Key, Identity
user_id	BIGINT	NOT NULL, Foreign Key
category_id	BIGINT	NULL, Composite Foreign Key
name	VARCHAR(150)	NOT NULL
issuer	VARCHAR(150)	NULL
issue_date	DATE	NULL
expiry_date	DATE	NULL
notes	TEXT	NULL
created_at	TIMESTAMPTZ	Default CURRENT_TIMESTAMP
updated_at	TIMESTAMPTZ	Default CURRENT_TIMESTAMP

Foreign keys:

* user_id references users.id.
* (user_id, category_id) references (categories.user_id, categories.id).

Unique constraint:

(user_id, id)

This composite unique constraint supports the composite foreign key used by the notifications table.

Check constraint:

expiry_date IS NULL OR issue_date IS NULL OR expiry_date > issue_date

This prevents an expiry date from being equal to or earlier than the issue date when both dates are provided.

Category ownership:

The composite foreign key ensures that a document cannot reference a category belonging to another user.

Deletion behaviour:

* Deleting a user deletes their documents.
* Deleting a category preserves associated documents and sets their category_id to NULL.

2.4 Reminders

Model: app/models/reminder.py
Table: reminders

Stores reminder scheduling information for documents.

Column	PostgreSQL Type	Constraints
id	BIGINT	Primary Key, Identity
item_id	BIGINT	NOT NULL, Foreign Key
reminder_date	TIMESTAMPTZ	NOT NULL
status	VARCHAR(20)	NOT NULL, Default pending
created_at	TIMESTAMPTZ	Default CURRENT_TIMESTAMP

Foreign key:

item_id references items.id.

Check constraint:

The status must be one of the following values:

* pending
* sent
* cancelled

Deletion behaviour:

Deleting a document also deletes its associated reminder records.

Implementation status: Database model implemented. Reminder scheduling and processing are pending.

2.5 Notifications

Model: app/models/notification.py
Table: notifications

Stores notification messages associated with users.

Column	PostgreSQL Type	Constraints
id	BIGINT	Primary Key, Identity
user_id	BIGINT	NOT NULL, Foreign Key
item_id	BIGINT	NULL, Composite Foreign Key
message	TEXT	NOT NULL
is_read	BOOLEAN	NOT NULL, Default FALSE
created_at	TIMESTAMPTZ	Default CURRENT_TIMESTAMP

Foreign keys:

* user_id references users.id.
* (user_id, item_id) references (items.user_id, items.id).

The composite foreign key ensures that a notification cannot reference a document belonging to a different user.

Deletion behaviour:

* Deleting a user deletes their notifications.
* Deleting a referenced document preserves the notification and sets item_id to NULL.

Implementation status: Database model implemented. Notification APIs and delivery workflows are pending.

2.6 Renewal History

Model: app/models/renewal_history.py
Table: renewal_history

Stores information about document expiry renewals.

Column	PostgreSQL Type	Constraints
id	BIGINT	Primary Key, Identity
item_id	BIGINT	NOT NULL, Foreign Key
old_expiry_date	DATE	NULL
new_expiry_date	DATE	NOT NULL
renewal_date	DATE	Default CURRENT_DATE
notes	TEXT	NULL
created_at	TIMESTAMPTZ	Default CURRENT_TIMESTAMP

Foreign key:

item_id references items.id.

Check constraint:

old_expiry_date IS NULL OR new_expiry_date > old_expiry_date

When an old expiry date is available, the new expiry date must be later.

Deletion behaviour:

Deleting a document also deletes its associated renewal history records.

Implementation status: Database model implemented. Renewal management functionality is pending.

⸻

3. Database Relationships

The following relationships are defined through foreign key constraints.

Parent Table	Child Table	Relationship
users	categories	One-to-Many
users	items	One-to-Many
users	notifications	One-to-Many
categories	items	One-to-Many
items	reminders	One-to-Many
items	notifications	One-to-Many
items	renewal_history	One-to-Many

Relationship Details

User → Category

One user can create multiple categories. Each category belongs to one user.

User → Item

One user can create multiple documents. Each document belongs to one user.

Category → Item

A category can contain multiple documents. A document can belong to one category or remain uncategorized.

Item → Reminder

One document can have multiple reminder records.

User → Notification

One user can have multiple notifications.

Item → Notification

A document can be referenced by multiple notifications. The document reference is optional.

Item → Renewal History

One document can have multiple renewal history records.

⸻

4. Foreign Key and Deletion Rules

The database uses foreign key constraints to maintain referential integrity.

Operation	Database Behaviour
Delete user	Deletes associated categories, documents and notifications
Delete category	Preserves documents and sets their category_id to NULL
Delete document	Deletes associated reminders and renewal history
Delete document	Preserves notifications and sets their item_id to NULL

The composite foreign keys in items and notifications also enforce user ownership at the database level.

⸻

5. Data Integrity Constraints

The database uses several types of constraints.

Primary Keys

Every table has an automatically generated BIGINT primary key.

Foreign Keys

Foreign keys maintain valid references between related tables.

Unique Constraints

* User email addresses must be unique.
* Category names must be unique within the same user’s account.
* Composite user and record identifiers are unique where required.

NOT NULL Constraints

Required information cannot be stored as NULL.

Examples include:

* User email and password hash.
* Category name and user ID.
* Document name and user ID.
* Reminder date and status.
* Notification message and user ID.
* Renewal history new expiry date and document ID.

Check Constraints

The database validates:

* Document expiry dates.
* Reminder status values.
* Renewal expiry dates.

These constraints provide an additional layer of protection beyond API-level validation.

⸻

6. Database Connection and Session Management

Database connection configuration is maintained in:

app/database/connection.py

The application uses:

* SQLAlchemy create_engine() to initialize the database engine.
* DATABASE_URL from environment variables for connection details.
* SessionLocal to create database sessions.
* SQLAlchemy DeclarativeBase as the base class for models.
* pool_pre_ping=True to check connections before using them.

The get_db() dependency in app/database/dependencies.py provides database sessions to API endpoints.

A session is closed after request processing finishes.

Database operations use SQLAlchemy queries, commits and refreshes as required.

⸻

7. Database Security

The database design includes the following protections:

* Passwords are stored as hashes rather than plain text.
* User-specific records contain a user_id reference where applicable.
* Composite foreign keys enforce ownership for document categories and notifications.
* Foreign key constraints prevent invalid references.
* Database credentials are loaded through environment variables.
* The application uses a separate database for automated tests.

The application also checks resource ownership in API queries before allowing users to access or modify documents and categories.

⸻

8. Database Development and Migrations

Database models are maintained under:

app/models/

SQLAlchemy is currently responsible for defining the application’s table structures and executing database operations.

Alembic is included in the project dependencies for database schema migration management.

Schema changes should be tracked through migrations as the database evolves.

Database migrations and the current schema should be kept synchronized.

⸻

9. Implementation Status

Database Component	Status
Users table	Implemented
Categories table	Implemented
Items table	Implemented
Reminders table model	Implemented
Notifications table model	Implemented
Renewal history table model	Implemented
User-category ownership constraints	Implemented
User-document ownership constraints	Implemented
Document date constraint	Implemented
Reminder status constraint	Implemented
Renewal date constraint	Implemented
Reminder processing	Planned
Notification delivery	Planned
Renewal management APIs	Planned
Database migration workflow	To be reviewed

⸻

10. Future Database Improvements

Potential improvements include:

* Indexes for frequently queried columns.
* Additional query optimization as data volume increases.
* Migration-based schema management.
* Improved reporting queries for dashboard statistics.
* Additional database constraints where new features require them.
* Performance testing with larger datasets.