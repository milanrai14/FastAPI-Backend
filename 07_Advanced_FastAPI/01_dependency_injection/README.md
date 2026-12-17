
# 01 - Dependency Injection in FastAPI

## Overview

Dependency Injection (DI) is a design pattern that allows
functions and classes to receive reusable resources or
functionality from external components.

FastAPI provides `Depends()` to implement dependency
injection automatically.

## Learning Objectives

- Understand Dependency Injection.
- Use Depends() in API endpoints.
- Create function-based dependencies.
- Implement class-based dependencies.
- Understand nested dependencies.
- Manage resources using yield dependencies.
- Apply dependencies at router level.

## Topics Covered

| File | Topic |
|------|-------|
| 01_basic_dependency.py | Basic Dependency |
| 02_dependency_with_function.py | Function Dependency |
| 03_dependency_with_class.py | Class Dependency |
| 04_nested_dependencies.py | Nested Dependencies |
| 05_dependency_with_yield.py | Yield Dependency |
| 06_router_level_dependencies.py | Router-Level Dependencies |

## Important Concepts

- Depends()
- Dependency Functions
- Class Dependencies
- Nested Dependencies
- Yield and Resource Cleanup
- APIRouter Dependencies

## Run the Examples

Install FastAPI and Uvicorn:

    pip install fastapi uvicorn

Run an individual file:

    uvicorn 01_basic_dependency:app --reload

Open API documentation:

    http://127.0.0.1:8000/docs

## Learning Outcome

After completing this module, you should understand
how FastAPI manages reusable dependencies, injects
resources into endpoints, and handles shared application
functionality.
