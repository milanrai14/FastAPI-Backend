# 04 - Role-Based Access Control

## Overview
RBAC restricts application access based on
the roles assigned to users.

## Technologies
- FastAPI
- Python
- Pydantic
- Enum
- Dependency Injection

## Concepts Covered
- Authentication vs Authorization
- User roles
- Role assignment
- Role verification
- Admin-only routes
- Multiple role access
- HTTP 403 Forbidden
- Reusable authorization dependencies

## Demo Tokens

| User | Token |
|------|-------|
| Admin | admin-demo-token |
| Manager | manager-demo-token |
| Employee | employee-demo-token |
| Customer | customer-demo-token |

## Endpoints

| Method | Endpoint | Access |
|--------|----------|--------|
| GET | /profile | All authenticated users |
| GET | /admin/dashboard | Admin |
| POST | /products | Admin, Manager |
| GET | /products | Admin, Manager, Employee |

## Run

uvicorn main:app --reload