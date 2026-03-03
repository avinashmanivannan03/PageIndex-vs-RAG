from pathlib import Path
from typing import Optional

from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware

from src.config.settings import settings
from src.utils.logging_utils import setup_logging, get_logger
from src.services.storage_service import storage_service
from src.handlers.rag_handler import rag_handler
from src.handlers.pageindex_handler import pageindex_handler
from src.handlers.query_handler import query_handler
from src.models.schemas import (
    DocumentUploadResponse,
    QueryRequest,
    QueryResponse,
    DocumentStatus,
)


setup_logging()
logger = get_logger()

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "service": settings.app_name,
        "status": "running",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/documents/upload", response_model=DocumentUploadResponse)
async def upload_document(file: UploadFile = File(...)) -> DocumentUploadResponse:
    try:
        filename = file.filename
        raw_dir = settings.data_dir / "raw"
        raw_dir.mkdir(parents=True, exist_ok=True)
        pdf_path = raw_dir / filename

        content = await file.read()
        pdf_path.write_bytes(content)

        doc_id = storage_service.create_document_record(filename=filename, raw_path=pdf_path)

        try:
            rag_handler.index_document(doc_id=doc_id, pdf_path=pdf_path)
            storage_service.mark_traditional_ready(doc_id)
        except Exception as e:
            logger.error(f"Traditional RAG indexing failed for {doc_id}: {e}")

        try:
            display_name = filename
            pi_doc_id = pageindex_handler.index_document(
                doc_id=doc_id,
                pdf_path=pdf_path,
                display_name=display_name,
            )
            storage_service.mark_pageindex_ready(doc_id, pi_doc_id)
        except Exception as e:
            logger.error(f"PageIndex indexing failed for {doc_id}: {e}")

        logger.info(f"Uploaded and indexed document {doc_id}")
        return DocumentUploadResponse(doc_id=doc_id, filename=filename)
    except Exception as e:
        logger.exception("Failed to upload document")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/documents/{doc_id}/status", response_model=DocumentStatus)
async def get_document_status(doc_id: str) -> DocumentStatus:
    record = storage_service.get_status(doc_id)
    if not record:
        raise HTTPException(status_code=404, detail="Document not found")
    return DocumentStatus(
        doc_id=doc_id,
        traditional_ready=bool(record.get("traditional_ready")),
        pageindex_ready=bool(record.get("pageindex_ready")),
    )


@app.post("/query", response_model=QueryResponse)
async def query_document(payload: QueryRequest) -> QueryResponse:
    try:
        response = query_handler.handle_query(payload)
        logger.info(f"Query {response.query_id} on doc {response.doc_id} via {response.backend}")
        return response
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        logger.exception("Query handling failed")
        raise HTTPException(status_code=500, detail="Internal server error")

