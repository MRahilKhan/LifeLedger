LifeLedger – Database Design

1. Database Overview

LifeLedger will use PostgreSQL as its relational database.

The database will initially contain six main tables:

1. users
2. categories
3. items
4. reminders
5. notifications
6. renewal_history

Each table will store a specific type of information.

2. Table Design

2.1 Users Table

Stores registered user information.

Column	Data Type	Constraint
id	BIGINT	Primary Key
name	VARCHAR(100)	NOT NULL
email	VARCHAR(255)	UNIQUE, NOT NULL
password_hash	VARCHAR(255)	NOT NULL
created_at	TIMESTAMPTZ	NOT NULL
updated_at	TIMESTAMPTZ	NOT NULL

2.2 Categories Table

Stores categories created by users.

Column	Data Type	Constraint
id	BIGINT	Primary Key
user_id	BIGINT	Foreign Key → users.id
name	VARCHAR(100)	NOT NULL
created_at	TIMESTAMPTZ	NOT NULL

A user can create multiple categories.

Category names must be unique for each user.

2.3 Items Table

Stores personal documents, subscriptions, warranties and other records.

Column	Data Type	Constraint
id	BIGINT	Primary Key
user_id	BIGINT	Foreign Key → users.id
category_id	BIGINT	Foreign Key → categories.id, Nullable
title	VARCHAR(150)	NOT NULL
description	TEXT	Nullable
issue_date	DATE	Nullable
expiry_date	DATE	Nullable
created_at	TIMESTAMPTZ	NOT NULL
updated_at	TIMESTAMPTZ	NOT NULL

Each item belongs to one user.

A category can contain multiple items.

Expiry status will initially be calculated dynamically rather than stored in the database.

2.4 Reminders Table

Stores reminders associated with individual items.

Column	Data Type	Constraint
id	BIGINT	Primary Key
item_id	BIGINT	Foreign Key → items.id
remind_at	TIMESTAMPTZ	NOT NULL
status	VARCHAR(20)	NOT NULL
sent_at	TIMESTAMPTZ	Nullable
created_at	TIMESTAMPTZ	NOT NULL

A single item can have multiple reminders.

Possible reminder statuses:

* PENDING
* SENT
* CANCELLED

2.5 Notifications Table

Stores notifications for users.

Column	Data Type	Constraint
id	BIGINT	Primary Key
user_id	BIGINT	Foreign Key → users.id
item_id	BIGINT	Foreign Key → items.id, Nullable
message	TEXT	NOT NULL
is_read	BOOLEAN	NOT NULL, DEFAULT FALSE
created_at	TIMESTAMPTZ	NOT NULL

A user can receive multiple notifications.

2.6 Renewal History Table

Maintains a history of document or subscription renewals.

Column	Data Type	Constraint
id	BIGINT	Primary Key
item_id	BIGINT	Foreign Key → items.id
previous_expiry_date	DATE	Nullable
new_expiry_date	DATE	NOT NULL
renewed_at	TIMESTAMPTZ	NOT NULL
notes	TEXT	Nullable

An item can have multiple renewal history entries.

3. Database Relationships

The initial relationships are:

* One user → Many categories
* One user → Many items
* One category → Many items
* One item → Many reminders
* One user → Many notifications
* One item → Many notifications
* One item → Many renewal history entries

4. Foreign Key Rules

* Deleting a user will delete their categories and items.
* Deleting an item will delete its reminders and renewal history.
* Deleting an item will also delete notifications linked to it.
* Deleting a category will set the associated items’ category_id to NULL.
* Deleting a user will delete their notifications.

5. Important Database Concepts

We will implement and understand these concepts during development:

Primary Key

Uniquely identifies each database record.

Foreign Key

Connects records between related tables.

Unique Constraint

Prevents duplicate values where uniqueness is required.

NOT NULL Constraint

Ensures required columns contain values.

Indexing

Improves query performance for frequently searched columns.

Joins

Allow us to retrieve related information from multiple tables.

Transactions

Ensure related database operations succeed or fail together.

6. Data Integrity and Security

* Every item must belong to a valid user.
* A user must not access another user’s records.
* A category assigned to an item must belong to the same user.
* Passwords must be stored as hashes.
* Foreign key constraints must protect relationships.
* Database operations must use transactions where appropriate.

7. Database Development Approach

We will learn database operations using raw SQL before depending on SQLAlchemy.

Planned learning sequence:

1. Create a PostgreSQL database.
2. Create tables using SQL.
3. Understand primary and foreign keys.
4. Insert, update and delete records.
5. Retrieve data using SELECT.
6. Learn WHERE, ORDER BY and GROUP BY.
7. Understand INNER JOIN and LEFT JOIN.
8. Learn indexes and transactions.
9. Implement the same database operations using SQLAlchemy.
10. Manage schema changes using Alembic migrations.