from fastapi import APIRouter, UploadFile, File
import os

from app.utils.file_loader import load_document
from app.services.rag_service import process_documents

router = APIRouter()

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")

async def upload_file(file: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as f:
        f.write(await file.read())

    documents = load_document(file_path)

    process_documents(documents)

    return {
        "message": "Document uploaded successfully"
    }