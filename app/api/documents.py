from fastapi import APIRouter, UploadFile, File
from pypdf import PdfReader
import os
import uuid

from app.utils.text_chunker import chunk_text
from app.services.embedding_service import embedding_service
from app.services.vector_store_instance import vector_store  # SHARED STORE

router = APIRouter(prefix="/documents", tags=["Documents"])

UPLOAD_DIR = "data/uploads"


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    # 1. Validate file
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files are supported"}

    # 2. Save file
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}.pdf")

    with open(file_path, "wb") as f:
        f.write(await file.read())

    # 3. Extract text
    reader = PdfReader(file_path)
    extracted_text = ""

    for page in reader.pages:
        extracted_text += page.extract_text() or ""

    # 4. Chunk text
    chunks = chunk_text(extracted_text)

    # 5. Generate embeddings & store in shared vector DB
    for idx, chunk in enumerate(chunks):
        # embedding = embedding_service.generate_embedding(chunk)
        embedding = embedding_service.generate_embedding(chunk)
        # vector_store.add_vector(
        #     vector=embedding,
        #     metadata={
        #         "chunk_id": idx,
        #         "content": chunk,
        #         "document_id": file_id,
        #         "source_file": file.filename
        #     }
        # )

        if not embedding or len(embedding) != 1536:
            continue   # skip bad chunk safely

        vector_store.add_vector(
            vector=embedding,
            metadata={
                "chunk_id": idx,
                "content": chunk,
                "document_id": file_id,
                "source_file": file.filename
            }
        )

    return {
        "document_id": file_id,
        "filename": file.filename,
        "total_chunks": len(chunks),
        "message": "Document uploaded, chunked, embedded, and indexed successfully"
    }
