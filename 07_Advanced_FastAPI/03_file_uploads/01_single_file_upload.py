"""
Single File Upload is the process of uploading one file from a client to a server through an
API endpoint.

For example, uploading one profile picture or one PDF document.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from pathlib import Path

app = FastAPI(title="Single File uploaded")

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.post("/upload")
async def upload_single_file(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(
            status_code=400, 
            detail="Filename is required"
        )
    file_path = UPLOAD_DIR / Path(file.filename).name

    content = await file.read()

    file_path.write_bytes(content)

    await file.close()

    return {
        "message": "File uploaded successfully", 
        "filename": file.filename, 
        "saved_path": str(file_path)
    }