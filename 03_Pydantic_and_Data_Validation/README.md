# 03. Pydantic and Data Validation

## Overview

This section focuses on **Pydantic and Data Validation in FastAPI**. Pydantic is a Python library used for data validation, parsing, and serialization. It helps ensure that incoming and outgoing data follows the expected structure, data types, and validation rules.

In FastAPI, Pydantic models are used to validate request bodies, define structured data, handle nested objects, and serialize data into Python dictionaries and JSON formats.

This section covers the fundamentals of Pydantic, from creating basic models to implementing custom validation rules and working with complex nested data.

## Learning Objectives

- Understand Pydantic and its role in FastAPI.
- Create data models using `BaseModel`.
- Work with different Python data types.
- Define required, optional, and default fields.
- Apply field constraints using `Field()`.
- Implement custom validation using `@field_validator` and `@model_validator`.
- Create nested Pydantic models.
- Work with lists of nested models.
- Understand model serialization and validation.
- Convert Pydantic models into dictionaries and JSON strings.

## Folder Structure

```text
03_Pydantic_and_Data_Validation/
│
├── 01_Base_Models/
│   ├── 1_basic_pydantic_model.py
│   ├── 2_model_with_different_data_types.py
│   └── 3_model_with_default_values.py
│
├── 02_Field_Validation/
│   ├── 1_field_constraints.py
│   ├── 2_field_with_description.py
│   └── 3_optional_and_required_fields.py
│
├── 03_Custom_Validators/
│   ├── 1_field_validator.py
│   ├── 2_model_validator.py
│   └── 3_custom_validation_rules.py
│
├── 04_Nested_Models/
│   ├── 1_basic_nested_model.py
│   ├── 2_nested_list_models.py
│   └── 3_complex_nested_models.py
│
└── 05_Model_Serialization/
    ├── 1_model_dump.py
    ├── 2_model_dump_json.py
    └── 3_model_validation.py
```

## Topics Covered

### 01. Base Models

Learn how to create Pydantic models using `BaseModel` and define structured data with Python type hints.

Topics:
- Basic Pydantic models.
- Models with different data types.
- Models with default values.

**Key Concepts:** `BaseModel`, `str`, `int`, `float`, `bool`, `list`, `dict`.

### 02. Field Validation

Learn how to validate individual model fields and define constraints to ensure that submitted data follows specific requirements.

Topics:
- Field constraints.
- Fields with descriptions and examples.
- Optional and required fields.

**Key Concepts:** `Field()`, `min_length`, `max_length`, `ge`, `le`, `gt`, `lt`, optional fields.

### 03. Custom Validators

Learn how to implement custom validation logic for application-specific requirements.

Topics:
- Field validators.
- Model validators.
- Custom validation rules.

**Key Concepts:** `@field_validator`, `@model_validator`, `ValueError`, validation modes.

### 04. Nested Models

Learn how to represent complex and hierarchical data structures by using one Pydantic model inside another.

Topics:
- Basic nested models.
- Nested models with lists.
- Complex nested models.

**Key Concepts:** Nested `BaseModel`, `list[Model]`, hierarchical data structures.

### 05. Model Serialization

Learn how to convert Pydantic model objects into different data formats and validate external data.

Topics:
- Model dumping.
- JSON serialization.
- Model validation.

**Key Concepts:** `model_dump()`, `model_dump_json()`, `model_validate()`, `model_validate_json()`.

## Technologies Used

- **Python** – Programming language.
- **Pydantic v2** – Data validation and serialization.
- **FastAPI** – Backend API development.
- **UV** – Python package and project management.

## Installation and Setup

### 1. Install Dependencies

Using UV:

```bash
uv add fastapi pydantic uvicorn
```

### 2. Run Python Files

Navigate to the required folder and execute individual files:

```bash
uv run python 1_basic_pydantic_model.py
```

For FastAPI integration, run the application using:

```bash
uv run uvicorn main:app --reload
```

## What I Learned

Through this section, I practiced:

- Creating reusable data models.
- Validating user input using Pydantic.
- Applying field-level constraints.
- Implementing custom business validation.
- Managing complex nested request data.
- Serializing Python objects into dictionaries and JSON.
- Validating external data before processing it.

## Learning Progress

-  Base Models
-  Field Validation
-  Custom Validators
-  Nested Models
-  Model Serialization

## Purpose

This module is part of my ongoing journey to learn **Python Backend Development and FastAPI**. It builds the foundation for developing structured, validated, and maintainable REST APIs.