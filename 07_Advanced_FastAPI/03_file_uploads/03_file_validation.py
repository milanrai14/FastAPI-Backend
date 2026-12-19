"""
File Validation is the process of checking whether an uploaded file meets predefined
conditions before accepting and saving it on the server. 

Validation helps prevent unwanted, unsupported, or excessively large files from being
uploaded.

Common file validation checks include:
1. File extension validation.
2. File type validation
3. File size validation.
4. Empty file validation.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from pathlib import Path

app = FastAPI()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}

MAX_FILE_SIZE = 2 * 1024 * 1024

