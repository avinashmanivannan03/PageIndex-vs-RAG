from typing import List
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter

from ..services.embeddings_service import embeddings_service
from ..services.llm_service import llm_service
from ..utils.pdf_utils import extract_text_from_pdf
from ..models.schemas import SourceChunk
from ..models.schemas import BackendType


class RAGHandler:
    def __init__(self):
        self.backend_type: BackendType = "traditional"

    def index_document(self, doc_id: str, pdf_path: Path) -> None:
        full_text = extract_text_from_pdf(pdf_path)
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1024,
            chunk_overlap=128,
            separators=["\n\n", "\n", " ", ""],
        )
        chunks = splitter.split_text(full_text)
        embeddings_service.build_index(doc_id, chunks)

    def answer_query(self, doc_id: str, query: str, top_k: int = 5) -> (str, List[SourceChunk]):
        results = embeddings_service.search(doc_id, query, k=top_k)
        chunks = embeddings_service.load_chunks(doc_id)

        context_parts = []
        sources: List[SourceChunk] = []

        for idx, score in results:
            text = chunks[idx]
            context_parts.append(text)
            sources.append(
                SourceChunk(
                    backend=self.backend_type,
                    doc_id=doc_id,
                    location=f"chunk_{idx}",
                    score=score,
                    preview=text[:200],
                )
            )

        context = "\n\n".join(context_parts)
        system_prompt = (
            "You are a retrieval-augmented assistant. Use only the provided context to answer. "
            "If the context is insufficient, say you do not know."
        )
        user_prompt = f"Question:\n{query}\n\nContext:\n{context}"
        answer = llm_service.generate_answer(system_prompt, user_prompt)
        return answer, sources


rag_handler = RAGHandler()

