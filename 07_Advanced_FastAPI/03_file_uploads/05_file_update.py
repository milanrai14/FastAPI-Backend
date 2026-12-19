"""
File Update is the process of replacing an existing file on the server with a newly uploaded
file.

For example:
-Updating a user's profile picture
-Replacing an exising PDF documents.
-Updating a product image.
-Replacing an old certificate with a new one

In FastAPI, the PUT HTTP method is commonly used to update an existing resource.
"""
from fastapi import FastAPI, File, UploadFile, HTTPException
from pathlib import Path

app = FastAPI()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.put("/update-file/{filename}")
async def update_file(filename: str, file: UploadFile = File(...)):
    if Path(filename).name != filename or filename in {".", ".."}:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="New filename is required"
        )
    existing_file = UPLOAD_DIR / filename

    if not existing_file.is_file():
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file cannot be empty"
        )
    existing_file.write_bytes(content)

    await file.close()

    return {
        "message": "File updated successfully",
        "filename": filename,
        "new_uploaded_filename": file.filename
    }