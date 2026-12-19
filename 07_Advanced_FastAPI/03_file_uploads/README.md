# 03 - File Uploads in FastAPI

## Overview

This module covers file handling and management in FastAPI. It demonstrates how to upload single and multiple files, validate uploaded files, retrieve file metadata, update existing files, and delete files from server storage.

## Learning Objectives

After completing this module, you will understand how to:

- Upload a single file using FastAPI.
- Upload multiple files in one request.
- Validate file extensions and file sizes.
- Retrieve uploaded file metadata.
- Update existing uploaded files.
- Delete files from server storage.
- Handle file-related HTTP exceptions.

## Project Structure

```text
03_file_uploads/
│
├── 01_single_file_upload.py
├── 02_multiple_file_upload.py
├── 03_file_validation.py
├── 04_file_metadata.py
├── 05_file_update.py
├── 06_file_delete.py
│
├── uploads/
│   └── .gitkeep
│
├── requirements.txt
└── README.md
```

## Topics Covered

### 01. Single File Upload

**Definition:** Single file upload is the process of uploading one file from a client to a server through an API endpoint.

Concepts:
- `UploadFile`
- `File(...)`
- `await file.read()`
- Saving uploaded files
- `await file.close()`

Endpoint: `POST /upload`

### 02. Multiple File Upload

**Definition:** Multiple file upload is the process of uploading two or more files to a server through a single API request.

Concepts:
- `list[UploadFile]`
- File iteration using `for` loops
- Processing multiple uploaded files
- Saving multiple files

Endpoint: `POST /upload-multiple`

### 03. File Validation

**Definition:** File validation is the process of checking whether an uploaded file meets predefined requirements before accepting and saving it.

Validation includes:
- File extension validation.
- File size validation.
- Empty file validation.
- Allowed file types.
- HTTP error handling.

Endpoint: `POST /upload-validated`

### 04. File Metadata

**Definition:** File metadata is information that describes an uploaded file, such as its filename, content type, extension, and size.

Metadata includes:
- Original filename.
- MIME content type.
- File size in bytes.
- File size in KB.
- File extension.

Endpoint: `POST /file-metadata`

### 05. File Update

**Definition:** File update is the process of replacing the contents of an existing file with a newly uploaded file.

Concepts:
- `PUT` HTTP method.
- Checking existing files.
- Reading replacement file contents.
- Updating existing file contents.
- Handling file-not-found errors.

Endpoint: `PUT /update-file/{filename}`

### 06. File Deletion

**Definition:** File deletion is the process of permanently removing an existing uploaded file from the server's storage.

Concepts:
- `DELETE` HTTP method.
- Checking whether a file exists.
- Deleting files using `Path.unlink()`.
- Handling invalid filenames.
- Handling file-not-found errors.

Endpoint: `DELETE /delete-file/{filename}`

## Requirements

- Python 3.10+
- FastAPI
- Uvicorn
- Python Multipart

## Installation

Install all required dependencies:

```bash
pip install -r requirements.txt
```

Or install using uv:

```bash
uv add fastapi uvicorn python-multipart
```

## Running the Application

Each Python file contains its own FastAPI application. Run one file at a time.

**1. Single File Upload**

```bash
uvicorn 01_single_file_upload:app --reload
```

**2. Multiple File Upload**

```bash
uvicorn 02_multiple_file_upload:app --reload
```

**3. File Validation**

```bash
uvicorn 03_file_validation:app --reload
```

**4. File Metadata**

```bash
uvicorn 04_file_metadata:app --reload
```

**5. File Update**

```bash
uvicorn 05_file_update:app --reload
```

**6. File Deletion**

```bash
uvicorn 06_file_delete:app --reload
```

## API Documentation

After starting the application, open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to test the available endpoints and upload files.

## Important FastAPI Concepts

| Concept | Description |
|---|---|
| `UploadFile` | Represents an uploaded file. |
| `File` | Declares a file upload parameter. |
| `File(...)` | Makes a file parameter required. |
| `multipart/form-data` | Encoding used for file uploads. |
| `file.filename` | Retrieves the original filename. |
| `file.content_type` | Retrieves the MIME content type. |
| `file.read()` | Reads uploaded file contents. |
| `file.close()` | Closes the uploaded file. |
| `Path()` | Handles filesystem paths. |
| `Path.unlink()` | Deletes a file. |
| `POST` | Commonly used to upload files. |
| `PUT` | Commonly used to update files. |
| `DELETE` | Deletes existing files. |
| `HTTPException` | Raises HTTP error responses. |

## HTTP Methods Used

| HTTP Method | Purpose |
|---|---|
| POST | Upload files and retrieve uploaded-file metadata. |
| PUT | Update an existing file. |
| DELETE | Delete an existing file. |

## Important Notes

- Uploaded files are stored in the `uploads/` directory.
- `python-multipart` is required to process file uploads.
- `UploadFile` is suitable for handling larger files compared with reading everything directly as `bytes`.
- Validate file extensions, actual file content, and file size before accepting uploads.
- Use unique server-generated filenames to avoid filename collisions.
- Apply authentication and authorization when managing user files.
- File deletion permanently removes the file from the specified storage location.

## Learning Outcome

By completing this module, you will have practical knowledge of file uploading, validation, metadata extraction, updating, and deletion using FastAPI.

These concepts are useful when developing real-world applications such as e-commerce platforms, document management systems, profile management systems, and content management systems.