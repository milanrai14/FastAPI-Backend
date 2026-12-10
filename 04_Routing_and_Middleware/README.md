# 04. Routing and Middleware – FastAPI

This module covers Routing and Middleware in **FastAPI**, focusing on organizing API endpoints, managing reusable dependencies, processing HTTP requests and responses, and configuring cross-origin communication between frontend and backend applications.

The goal of this module is to understand how to build modular, scalable, and maintainable backend applications using FastAPI.

## 📂 Folder Structure

```text
04_Routing_and_Middleware/
│
├── 01_api_routers/
│   ├── main.py
│   └── routers/
│       ├── __init__.py
│       ├── user_router.py
│       └── product_router.py
│
├── 02_router_prefix/
│   ├── main.py
│   └── routers/
│       ├── __init__.py
│       ├── user_router.py
│       └── product_router.py
│
├── 03_dependencies/
│   ├── main.py
│   ├── dependencies/
│   │   ├── __init__.py
│   │   ├── common.py
│   │   └── authentication.py
│   └── routers/
│       ├── __init__.py
│       └── user_router.py
│
├── 04_custom_middleware/
│   ├── main.py
│   └── middleware/
│       ├── __init__.py
│       └── custom_middleware.py
│
└── 05_cors/
    ├── main.py
    └── middleware/
        ├── __init__.py
        └── cors_config.py
```

## 📚 Topics Covered

### 01. API Routers

**Definition:** API Routers are used to organize API endpoints into separate modules instead of defining all endpoints in a single application file.

**Concepts Covered:**
- Introduction to `APIRouter`.
- Creating separate router files.
- Organizing user and product endpoints.
- Registering routers using `include_router()`.
- Building modular API applications.

### 02. Router Prefix

**Definition:** Router Prefix is a common URL path added to all endpoints registered under a particular router.

**Concepts Covered:**
- Understanding router prefixes.
- Configuring prefixes using `prefix`.
- Organizing endpoints using common URL paths.
- Using tags for API documentation.
- Implementing API versioning.

**Example:**
```text
/api/v1/users
/api/v1/products
```

### 03. Dependencies

**Definition:** Dependencies are reusable functions, classes, or callables that provide common functionality to API endpoints using FastAPI's `Depends()`.

**Concepts Covered:**
- Introduction to dependency injection.
- Understanding `Depends()`.
- Creating reusable dependency functions.
- Query parameter dependencies.
- Header-based authentication.
- Handling authentication errors using `HTTPException`.

### 04. Custom Middleware

**Definition:** Middleware is a component that processes HTTP requests before they reach API endpoints and processes responses before they are returned to clients.

**Concepts Covered:**
- Understanding middleware.
- Creating custom middleware.
- Using `BaseHTTPMiddleware`.
- Understanding the `dispatch()` method.
- Request and response processing.
- Request logging.
- Measuring API execution time.
- Adding custom response headers.

### 05. CORS (Cross-Origin Resource Sharing)

**Definition:** CORS is a browser security mechanism that controls whether a frontend application from one origin can access resources from another origin.

**Concepts Covered:**
- Understanding CORS.
- Understanding origins.
- Configuring `CORSMiddleware`.
- Setting allowed origins.
- Configuring HTTP methods.
- Configuring request headers.
- Allowing credentials.
- Connecting React frontend applications with FastAPI backends.

## 🛠️ Technologies & Tools

- **Python** – Backend programming language.
- **FastAPI** – Python web framework.
- **Uvicorn** – ASGI server.
- **Pydantic** – Data validation.
- **Swagger UI** – Interactive API documentation.
- **VS Code** – Code editor.
- **UV** – Python package and project manager.

## ⚙️ Installation & Setup

### 1. Install Dependencies

From your project environment, install FastAPI and Uvicorn:

```bash
uv add fastapi uvicorn
```

### 2. Navigate to a Topic Folder

For example:

```bash
cd 01_api_routers
```

### 3. Run the FastAPI Application

```bash
uv run uvicorn main:app --reload
```

### 4. Access API Documentation

After starting the server, open:

| Documentation | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| Application | http://127.0.0.1:8000/ |

**Note:** Run each topic independently from its respective folder because each topic contains its own `main.py` application.

## 🎯 Learning Objectives

After completing this module, you should be able to:

- Organize FastAPI applications using APIRouter.
- Create modular API endpoint structures.
- Configure router prefixes and API versioning.
- Implement reusable dependencies.
- Understand dependency injection using `Depends()`.
- Implement basic authentication dependencies.
- Create custom middleware for request and response processing.
- Measure API execution time.
- Configure CORS for frontend-backend communication.
- Build more organized and maintainable FastAPI applications.

## 📖 Learning Approach

This module is part of my hands-on **FastAPI Backend Development learning journey**. Each topic contains separate Python files with practical implementations to understand backend concepts step by step.

The focus is on learning the fundamentals, writing clean code, understanding how FastAPI works internally, and developing practical backend engineering skills.

---

**Part of:** FastAPI Backend Fundamentals  
**Module:** 04 – Routing and Middleware  
**Status:** Learning in Progress