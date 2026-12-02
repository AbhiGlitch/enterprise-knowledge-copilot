
from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import shutil

from backend.services.document_service import load_document
from backend.services.chunk_service import split_documents
from backend.services.vector_store_service import create_vector_store


router = APIRouter()

UPLOAD_DIR = "documents"
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    filename = os.path.basename(file.filename or "")

    if not filename.lower().endswith((".pdf", ".txt")):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    file_path = os.path.join(UPLOAD_DIR, filename)

    if os.path.exists(file_path):
        raise HTTPException(
            status_code=409,
            detail="A document with this filename already exists"
        )

    total_size = 0

    try:
        with open(file_path, "wb") as buffer:
            while True:
                content = await file.read(1024 * 1024)

                if not content:
                    break

                total_size += len(content)

                if total_size > MAX_FILE_SIZE:
                    raise HTTPException(
                        status_code=413,
                        detail="File size must not exceed 10 MB"
                    )

                buffer.write(content)

        documents = load_document(file_path)
        chunks = split_documents(documents)
        create_vector_store(chunks)

        return {
            "message": "Document uploaded and processed successfully",
            "filename": filename,
            "chunks_created": len(chunks)
        }

    except Exception:
        if os.path.exists(file_path):
            os.remove(file_path)
        raise

    finally:
        await file.close()
