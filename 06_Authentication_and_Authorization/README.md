# 06 - Authentication and Authorization

## Overview

This section focuses on implementing authentication and authorization mechanisms using **FastAPI**. It covers how to securely store user passwords, authenticate users, manage access tokens, and control access to application resources.

Authentication verifies the identity of a user, whereas authorization determines what resources or actions an authenticated user is allowed to access.

This section provides practical implementations of password hashing, OAuth2, JWT authentication, Role-Based Access Control (RBAC), and Permission-Based Access Control.

## Learning Objectives

- Understand authentication and authorization fundamentals.
- Implement secure password hashing and verification.
- Understand OAuth2 security schemes and Bearer authentication.
- Generate and validate JWT access tokens.
- Protect API endpoints using authentication dependencies.
- Implement Role-Based Access Control (RBAC).
- Implement fine-grained permission-based authorization.
- Understand how authentication and authorization work together in backend applications.

## Technologies Used

- Python
- FastAPI
- Pydantic
- pwdlib
- Argon2
- PyJWT
- OAuth2
- Uvicorn

## Folder Structure

```text
06_Authentication_and_Authorization/
│
├── 01_Password_Hashing/
│   ├── main.py
│   ├── hashing.py
│   ├── requirements.txt
│   └── README.md
│
├── 02_OAuth2/
│   ├── main.py
│   ├── oauth2.py
│   ├── dependencies.py
│   ├── schemas.py
│   ├── requirements.txt
│   └── README.md
│
├── 03_JWT_Authentication/
│   ├── main.py
│   ├── security.py
│   ├── jwt_handler.py
│   ├── dependencies.py
│   ├── schemas.py
│   ├── requirements.txt
│   └── README.md
│
├── 04_Role_Based_Access_Control/
│   ├── main.py
│   ├── models.py
│   ├── roles.py
│   ├── dependencies.py
│   ├── requirements.txt
│   └── README.md
│
├── 05_Permission_Based_Access_Control/
│   ├── main.py
│   ├── models.py
│   ├── permissions.py
│   ├── dependencies.py
│   ├── requirements.txt
│   └── README.md
│
└── README.md
```

## Modules Covered

### 01. Password Hashing

Learn how to securely store user passwords using one-way hashing algorithms.

Topics:
- Password hashing fundamentals
- Hashing vs encryption
- Salt and password security
- Argon2 password hashing
- Password verification
- pwdlib library

### 02. OAuth2

Understand the OAuth2 authorization framework and how it is used to obtain access tokens and protect API endpoints.

Topics:
- OAuth2 fundamentals
- OAuth2 security schemes
- OAuth2PasswordBearer
- OAuth2PasswordRequestForm
- Bearer token authentication
- Dependency injection using Depends()
- Protected API endpoints

### 03. JWT Authentication

Learn how to implement token-based authentication using JSON Web Tokens.

Topics:
- JWT fundamentals
- JWT structure: Header, Payload and Signature
- JWT generation and verification
- Access tokens
- Token expiration
- Secret keys and signing algorithms
- Current user authentication
- Protected routes

### 04. Role-Based Access Control (RBAC)

Learn how to restrict application access based on roles assigned to users.

Topics:
- Role-Based Access Control
- User roles and role assignment
- Admin, Manager, Employee and Customer roles
- Role verification
- Admin-only endpoints
- Multiple-role access
- Authorization dependencies

### 05. Permission-Based Access Control

Learn how to control access based on individual user permissions and specific application actions.

Topics:
- Permission-based authorization
- Resource-level permissions
- Action-level permissions
- Permission assignment
- Permission verification
- Fine-grained access control
- Reusable authorization dependencies

## Authentication and Authorization Workflow

The following workflow demonstrates how these concepts work together in a backend application:

1. **User Registration:** A user creates an account by providing registration details.
2. **Password Hashing:** The application hashes the password before storing it.
3. **User Login:** The application verifies the submitted credentials.
4. **JWT Generation:** The server generates an access token after successful authentication.
5. **Token Verification:** The server validates the token when the user accesses protected endpoints.
6. **Role Verification:** The application checks the user's assigned role.
7. **Permission Verification:** The application checks whether the user is authorized to perform the requested action.
8. **Access Control:** The application grants or denies access to the requested resource.

## Installation and Setup

Install the required dependencies:

```bash
pip install fastapi uvicorn pwdlib[argon2] PyJWT python-multipart email-validator
```

Activate your existing virtual environment before installing the packages.

## Running the Applications

Each module is designed to run independently.

Navigate to the required module directory:

```bash
cd 01_Password_Hashing
```

Run the FastAPI application:

```bash
uvicorn main:app --reload
```

Access the interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Repeat the process for the other modules.

## Important HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 422 | Unprocessable Entity |

## Key Takeaways

By completing this section, you will understand how authentication and authorization are implemented in FastAPI applications. You will gain practical experience with secure password storage, token-based authentication, role management, and permission-based access control.

These concepts provide the foundation for developing secure, scalable, and maintainable backend applications.

## Future Improvements

- Integrate authentication with SQLAlchemy and PostgreSQL.
- Implement database-backed user and role management.
- Implement refresh token functionality.
- Add user account verification and password reset.
- Implement dynamic role and permission management.
- Build a complete authentication and authorization system.
