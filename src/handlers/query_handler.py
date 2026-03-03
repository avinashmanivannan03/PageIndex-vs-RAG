from typing import Tuple, List

from pathlib import Path

from ..models.schemas import QueryRequest, QueryResponse, SourceChunk
from ..services.storage_service import storage_service
from ..handlers.rag_handler import rag_handler
from ..handlers.pageindex_handler import pageindex_handler
from ..utils.id_utils import generate_query_id


class QueryHandler:
    def handle_query(self, payload: QueryRequest) -> QueryResponse:
        record = storage_service.get_document(payload.doc_id)
        if not record:
            raise ValueError("Document not found")

        backend = payload.backend
        pdf_path = Path(record["raw_path"])
        query_id = generate_query_id()

        if backend == "traditional":
            if not record.get("traditional_ready"):
                raise ValueError("Traditional RAG index not ready for this document")
            answer, sources = rag_handler.answer_query(
                doc_id=payload.doc_id,
                query=payload.query,
            )
        elif backend == "pageindex":
            if not record.get("pageindex_ready"):
                raise ValueError("PageIndex index not ready for this document")
            pi_doc_id = record.get("pageindex_doc_id")
            answer, sources = pageindex_handler.answer_query(
                pi_doc_id=pi_doc_id,
                doc_id=payload.doc_id,
                query=payload.query,
                thinking=payload.thinking or False,
            )
        else:
            raise ValueError("Unsupported backend")

        return QueryResponse(
            query_id=query_id,
            doc_id=payload.doc_id,
            backend=backend,
            answer=answer,
            sources=sources,
        )


query_handler = QueryHandler()

