"""
Multiple File Upload is the process of uploading two or more files to a server through a 
single API request.

For example:
1. Uploading multiple product image
2. Uploading multiple student certificates.
3. Uploading multiple documents.
"""

from fastapi import FastAPI, File, UploadFile, HTTPException
from pathlib import Path

app = FastAPI(title="Multiple File Upload")

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.post("/upload-multiple")
async def upload_multiple_files(files: list[UploadFile]= File(...)):
    uploaded_files = []

    for file in files:
        if not file.filename:
            raise HTTPException(
                status_code=400,
                detail="Filename is required."
            )
        file_path = UPLOAD_DIR / Path(file.filename).name

        content = await file.read()
        file_path.write_bytes(content)

        uploaded_files.append({
            "filename": file.filename, 
            "saved_path": str(file_path)
        })
        await file.close()
    return {
        "message": "Multiple files uploaded successfully",
        "total_files": len(uploaded_files),
        "files": uploaded_files
    }       