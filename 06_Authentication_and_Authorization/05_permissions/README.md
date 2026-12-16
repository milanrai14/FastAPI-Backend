# 05 - Permission-Based Access Control

## Overview
Permission-based access control determines
which actions users can perform on resources.

## Technologies
- FastAPI
- Python
- Pydantic
- Enum
- Dependency Injection

## Concepts Covered
- Permissions
- Resource-level permissions
- Action-level permissions
- Permission assignment
- Permission verification
- Fine-grained authorization
- Reusable authorization dependencies

## Demo Tokens

| User | Token |
|------|-------|
| Admin | admin-demo-token |
| Manager | manager-demo-token |
| Employee | employee-demo-token |
| Customer | customer-demo-token |

## Endpoints

| Method | Endpoint | Required Permission |
|--------|----------|---------------------|
| GET | /profile | Authenticated user |
| POST | /products | product:create |
| GET | /products | product:read |
| PUT | /products/{id} | product:update |
| DELETE | /products/{id} | product:delete |
| DELETE | /users/{id} | user:delete |

## Run

uvicorn main:app --reload