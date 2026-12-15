# 03 - JWT Authentication

## Overview
JWT authentication allows users to authenticate
using signed JSON Web Tokens.

## Technologies
- FastAPI
- PyJWT
- pwdlib
- Argon2
- OAuth2PasswordBearer

## Concepts Covered
- JWT structure
- Header, Payload and Signature
- Access tokens
- Token generation
- Token expiration
- Token verification
- Current user dependency
- Protected endpoints

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /register | Register user |
| POST | /login | Authenticate user |
| GET | /users/me | Get current user |
| GET | /dashboard | Protected dashboard |

## Run

uvicorn main:app --reload