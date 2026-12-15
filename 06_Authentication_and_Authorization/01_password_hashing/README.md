
# 01 - Password Hashing

## Overview
Password hashing is the process of converting a
plain-text password into a one-way hash before
storing it.

## Technologies
- FastAPI
- Python
- pwdlib
- Argon2

## Concepts Covered
- Password hashing
- Hashing vs encryption
- Argon2
- Salt
- Password verification
- Secure password storage

## Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /register | Register a user |
| POST | /login | Verify user credentials |
| GET | / | API welcome message |

## Run

uvicorn main:app --reload

## API Documentation

http://127.0.0.1:8000/docs
