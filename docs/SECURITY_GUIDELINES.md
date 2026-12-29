LifeLedger – Security Guidelines

1. Purpose

This document defines the security practices that must be followed during LifeLedger development.

Security must be considered from the beginning rather than added after development.

2. Password Security

* Never store passwords in plain text.
* Use a secure password hashing algorithm such as Argon2.
* Never return password hashes through APIs.
* Validate passwords during registration and login.

3. Environment Variables

* Store database credentials in .env.
* Store secret keys in environment variables.
* Never hardcode passwords or API keys.
* Keep .env out of Git.
* Maintain .env.example with placeholder values.

4. Authentication and Authorization

* Protect private API endpoints.
* Authenticate users before allowing access to protected resources.
* Verify resource ownership on every relevant request.
* Prevent users from accessing another user’s records.
* Implement secure token handling.

5. Database Security

* Use parameterized queries.
* Avoid constructing SQL queries through unsafe string concatenation.
* Apply primary keys, foreign keys and appropriate constraints.
* Validate data before database insertion.
* Use database transactions for related operations.
* Follow the principle of least privilege for database accounts.

6. API Security

* Validate all incoming request data.
* Return appropriate HTTP status codes.
* Avoid exposing internal errors or sensitive information.
* Apply authentication to protected endpoints.
* Configure CORS with trusted origins only.

7. File and Data Security

If document uploads are introduced:

* Validate file extensions and content types.
* Restrict file sizes.
* Generate safe server-side filenames.
* Do not execute uploaded files.
* Store uploaded files outside publicly accessible directories.
* Restrict access to files based on ownership.

8. Git and GitHub Security

Before pushing code to GitHub:

* Verify .gitignore.
* Never commit .env.
* Never commit passwords, tokens or private keys.
* Review files before committing.
* Use .env.example with dummy placeholder values.
* Scan repositories for exposed secrets.
* Remember that deleting a secret from the latest commit does not necessarily remove it from Git history.

9. Logging Security

* Never log passwords.
* Never log authentication tokens.
* Avoid logging database credentials.
* Do not expose sensitive personal information in application logs.

10. Security Testing

Security checks will include:

* Unauthorized API access tests.
* Cross-user data access tests.
* Invalid input tests.
* Authentication tests.
* Database constraint tests.
* Secret scanning before repository uploads.

11. Security Principle

Every user must have access only to their own data.

Security, privacy and data integrity must be maintained throughout the development lifecycle.