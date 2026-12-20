# FastAPI Backend Journey 🚀

A structured journey into Python backend development using **FastAPI**, covering backend fundamentals, API development, data validation, database integration, authentication, advanced concepts, and software testing.

This repository documents my hands-on learning, practical implementations, and progress toward building scalable, maintainable, and production-oriented backend applications.

## 📚 Learning Roadmap

The repository is organized into eight modules, progressing from Python backend fundamentals to advanced FastAPI development.

### 01. Python Backend Fundamentals
Understanding the foundations of Python backend development.

- Python fundamentals for backend development
- Object-Oriented Programming (OOP)
- Functions and modules
- Exception handling
- Virtual environments and package management
- Working with APIs and HTTP fundamentals
- JSON and data serialization

### 02. FastAPI Fundamentals
Learning how to build REST APIs using FastAPI.

- Introduction to FastAPI
- Application setup and project initialization
- Path and query parameters
- Request bodies
- HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Response models
- HTTP status codes
- Automatic API documentation (Swagger UI and ReDoc)

### 03. Pydantic and Data Validation
Understanding data validation and serialization using Pydantic.

- Pydantic models
- Field validation
- Required and optional fields
- Custom validators
- Field constraints
- Nested models
- Model configuration
- Serialization and deserialization

### 04. Routing and Middleware
Learning how to organize API endpoints and manage request-response processing.

- APIRouter
- Route organization
- Path operations
- Dependencies
- Middleware fundamentals
- Custom middleware
- CORS middleware
- Request and response processing

### 05. Database Integration
Connecting FastAPI applications with relational databases.

- Database fundamentals
- SQLAlchemy ORM
- Database engines and connections
- Database sessions
- Models and relationships
- CRUD operations
- SQLAlchemy synchronous and asynchronous operations
- Database migrations with Alembic
- MySQL and MariaDB integration

### 06. Authentication and Authorization
Implementing secure authentication and access control.

- Authentication vs Authorization
- Password hashing
- OAuth2
- OAuth2PasswordBearer
- JWT authentication
- Access tokens and token expiration
- Role-Based Access Control (RBAC)
- Protected routes
- User permissions

### 07. Advanced FastAPI
Exploring advanced features and backend architecture.

- Dependency Injection
- Background Tasks
- File Uploads
- WebSockets
- Real-Time Communication
- Lifespan Events
- Async Database Operations
- Error Handling
- Backend Architecture
- Project Structure
- Service Layer
- Repository Pattern
- Separation of Concerns
- Environment Configuration

### 08. Testing
Learning how to test backend applications and ensure code reliability.

- Pytest
- FastAPI TestClient
- Unit Testing
- Integration Testing
- Mocking
- Test Fixtures
- Assertions
- Parametrized Testing
- Testing API Endpoints
- Testing Database Operations

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Backend Framework | FastAPI |
| Data Validation | Pydantic |
| ORM | SQLAlchemy |
| Databases | MySQL, MariaDB, SQLite |
| Authentication | OAuth2, JWT |
| Database Migration | Alembic |
| Testing | Pytest, TestClient |
| Package Management | uv |
| API Documentation | Swagger UI, ReDoc |
| Development Tools | VS Code, Git, GitHub |

## 📁 Repository Structure

```text
FastAPI-Backend/
│
├── 01_Python_Backend_Fundamentals/
│
├── 02_FastAPI_Fundamentals/
│
├── 03_Pydantic_and_Data_Validation/
│
├── 04_Routing_and_Middleware/
│
├── 05_Database_Integration/
│
├── 06_Authentication_and_Authorization/
│
├── 07_Advanced_FastAPI/
│
├── 08_Testing/
│
└── README.md
```

Each module contains practical examples, organized Python files, and supporting documentation to make learning easier and more structured.

## ⚙️ Getting Started

### Prerequisites

- Python 3.10+
- Basic Python programming knowledge
- Git
- VS Code or another Python IDE

### Clone the Repository

```bash
git clone https://github.com/milanrai14/FastAPI-Backend.git

cd FastAPI-Backend
```

### Create a Virtual Environment

```bash
uv venv
```

### Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### Install Dependencies

Install the dependencies required for the module you are studying:

```bash
uv pip install fastapi uvicorn sqlalchemy pydantic
```

### Run a FastAPI Application

```bash
uv run uvicorn app.main:app --reload
```

Access the API documentation:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

*Run the command from the relevant module directory containing the `app` package.*

## 🎯 Learning Objectives

By completing this repository, the main objectives are to:

- Build a strong foundation in Python backend development.
- Design and develop RESTful APIs using FastAPI.
- Implement data validation and serialization with Pydantic.
- Integrate relational databases using SQLAlchemy.
- Implement authentication and authorization mechanisms.
- Understand asynchronous programming in backend applications.
- Apply clean code principles and backend architecture patterns.
- Write unit and integration tests for reliable applications.
- Develop maintainable and scalable backend systems.


*Module organization and practical implementations are being developed and refined as part of the learning process.*

## 🔗 Connect

**GitHub:** [@milanrai14](https://github.com/milanrai14)

---

⭐ If you find this repository useful, consider giving it a star!

**Learning by Building. Improving Through Practice.**