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

@app.post("/upload-validated")
async def upload_validated_file(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(
            status_code=400, 
            detail="Filename is required."
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400, 
            detail="File type not allowed"
        )
    content = await file.read(MAX_FILE_SIZE + 1)

    if len(content) == 0:
        raise HTTPException(
            status_code=400, 
            detail="Empty files are not allowed"
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413, 
            detail="File size must no exceed 2 MB"
        )

    file_path = UPLOAD_DIR / Path(file.filename).name

    file_path.write_bytes(content)

    await file.close()

    return {
        "message": "File validated and uploaded successfully",
        "filename": file.filename,
        "size": len(content),
        "extension": extension
    }