# FastAPI Fundamentals

A hands-on learning repository covering the fundamentals of **FastAPI** for Python backend development. This repository is organized into structured modules, starting with the introduction to FastAPI and progressing through API development, request handling, HTTP methods, status codes, and API documentation.

The goal is to build a strong foundation for developing RESTful APIs and preparing for real-world backend and AI engineering projects.

## 📁 Project Structure

```text
FastAPI-Fundamentals/
│
├── 01_introduction/
│   ├── 1_what_is_fastapi.py
│   ├── 2_fastapi_vs_flask.py
│   └── 3_rest_api_fundamentals.py
│
├── 02_fastapi/
│   ├── 1_create_fastapi_app.py
│   └── 2_run_fastapi_server.py
│
├── 03_path_parameters/
│   ├── 1_basic_path_parameters.py
│   ├── 2_multiple_path_parameters.py
│   └── 3_path_parameter_types.py
│
├── 04_query_parameters/
│   ├── 1_basic_query_parameters.py
│   ├── 2_optional_query_parameters.py
│   └── 3_query_parameter_validation.py
│
├── 05_request_body/
│   ├── 1_basic_request_body.py
│   ├── 2_pydantic_models.py
│   ├── 3_nested_request_body.py
│   └── 4_request_body_validation.py
│
├── 06_request_methods/
│   ├── 1_get_method.py
│   ├── 2_post_method.py
│   ├── 3_put_method.py
│   ├── 4_patch_method.py
│   └── 5_delete_method.py
│
├── 07_status_codes/
│   ├── 1_common_status_codes.py
│   ├── 2_status_code_in_fastapi.py
│   └── 3_http_exception.py
│
├── 08_api_documentation/
│   ├── 1_swagger_documentation.py
│   ├── 2_redoc_documentation.py
│   └── 3_api_metadata.py
│
├── pyproject.toml
└── README.md
```

## 📚 Learning Modules

### 01. Introduction

Understand the basic concepts of FastAPI and RESTful API development.

- What is FastAPI?
- FastAPI vs Flask
- REST API fundamentals

### 02. FastAPI Setup

Learn how to create and run your first FastAPI application.

- Creating a FastAPI application
- Understanding the FastAPI instance
- Running the development server using Uvicorn

### 03. Path Parameters

Learn how to extract values directly from API endpoint URLs.

- Basic path parameters
- Multiple path parameters
- Path parameter data types
- Automatic type validation

### 04. Query Parameters

Understand how to pass additional information through URL query strings.

- Basic query parameters
- Optional query parameters
- Query parameter validation
- Using `Query()` for validation and constraints

### 05. Request Body

Learn how to receive and validate structured data from API clients.

- Basic request body
- Pydantic models
- Nested request body
- Request body validation
- Using `BaseModel` and `Field()`

### 06. HTTP Request Methods

Understand the HTTP methods used to perform CRUD operations in REST APIs.

| Method | Purpose |
|---|---|
| GET | Retrieve resources |
| POST | Create new resources |
| PUT | Replace an existing resource |
| PATCH | Partially update a resource |
| DELETE | Remove a resource |

### 07. HTTP Status Codes

Learn how to communicate API request results using standard HTTP status codes.

- Common HTTP status codes
- Returning custom status codes in FastAPI
- Handling errors using `HTTPException`

### 08. API Documentation

Explore FastAPI's automatic API documentation features.

- Swagger UI documentation
- ReDoc documentation
- API metadata and configuration


Open your browser:

| Resource | URL |
|---|---|
| API Base URL | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |

## 🛠️ Technologies Used

- **Python** – Backend programming language
- **FastAPI** – Modern Python web framework
- **Uvicorn** – ASGI server
- **Pydantic** – Data validation and serialization
- **HTTP** – Communication protocol for REST APIs
- **uv** – Python package and project manager

## 🎯 Learning Objectives

By completing this repository, you will be able to:

- Understand the fundamentals of FastAPI and RESTful API architecture.
- Create and run FastAPI applications.
- Work with path parameters and query parameters.
- Receive and validate request bodies using Pydantic.
- Implement CRUD operations using HTTP methods.
- Handle HTTP status codes and API exceptions.
- Explore and configure automatic API documentation.
- Build a foundation for developing real-world backend applications.


## 📌 Repository Purpose

This repository is part of my continuous learning journey in **Python Backend Development and AI Engineering**. It contains practical examples and structured implementations to strengthen my understanding of FastAPI and backend development fundamentals.

---

**Learning Day By Day!!**