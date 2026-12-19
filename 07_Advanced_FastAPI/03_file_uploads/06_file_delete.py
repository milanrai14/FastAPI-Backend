"""
File Deletion is the process of permanently removing an existing uploaded file from the 
server's storage.

In FastAPI, we commonly use the HTTP DELETE method to delete an existing file.
"""
from fastapi import FastAPI, HTTPException
from pathlib import Path

app = FastAPI()


UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.delete("/delete-file/{filename}")
async def delete_file(filename: str):
    if Path(filename).name != filename or filename in {".", ".."}:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    file_path = UPLOAD_DIR / filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    file_path.unlink()

    return{
        "message": "File deleted successfully", 
        "filename": filename
    }