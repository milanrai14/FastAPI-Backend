# 02 - OAuth2

## Overview
OAuth2 is an authorization framework used to
grant limited access to protected resources.

## Technologies
- FastAPI
- OAuth2
- OAuth2PasswordBearer
- OAuth2PasswordRequestForm
- pwdlib

## Concepts Covered
- OAuth2 fundamentals
- Bearer authentication
- Token endpoint
- Access tokens
- Dependency injection
- Protected routes

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /register | Register user |
| POST | /token | Generate access token |
| GET | /users/me | Get authenticated user |

## Run

uvicorn main:app --reload