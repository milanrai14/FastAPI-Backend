"""
File Metadata refers to information that describes an uploaded file rather than the actual
content os that file.

For example, when a user uploads a PDF, its metadata can include its filename, content type, and file size.

Common File Metadata
Metadata    	Description                 	Example
Filename    	Original name of the file	    report.pdf
Content Type	MIME type of the file	        application/pdf
File Size   	Size of the uploaded file   	2048 bytes
Extension   	File extension	                .pdf
"""
from fastapi import FastAPI, File, UploadFile, HTTPException
from pathlib import Path

app = FastAPI()


@app.post("/file-metadata")
async def get_file_metadata(
    file: UploadFile = File(...)
):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    content = await file.read()

    file_size = len(content)

    extension = Path(file.filename).suffix.lower()

    metadata = {
        "filename": file.filename,
        "content_type": file.content_type,
        "file_size": file_size,
        "file_size_kb": round(file_size / 1024, 2),
        "extension": extension
    }

    await file.close()

    return {
        "message": "File metadata retrieved successfully",
        "metadata": metadata
    }