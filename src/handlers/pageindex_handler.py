from typing import List
from pathlib import Path

from ..services.pageindex_service import pageindex_service
from ..services.llm_service import llm_service
from ..models.schemas import SourceChunk, BackendType


class PageIndexHandler:
    def __init__(self):
        self.backend_type: BackendType = "pageindex"

    def index_document(self, doc_id: str, pdf_path: Path, display_name: str) -> str:
        pi_doc_id = pageindex_service.create_document(pdf_path, display_name=display_name)
        pageindex_service.start_tree_build(pi_doc_id)
        pageindex_service.wait_until_ready(pi_doc_id)
        return pi_doc_id

    def answer_query(
        self,
        pi_doc_id: str,
        doc_id: str,
        query: str,
        thinking: bool = False,
    ) -> (str, List[SourceChunk]):
        response = pageindex_service.submit_query(
            pi_doc_id=pi_doc_id,
            query=query,
            thinking=thinking,
        )

        # Extract answer from chat completion response
        answer = ""
        if response.get("choices"):
            answer = response["choices"][0]["message"]["content"]
        
        # For now, return empty sources since we're using chat_completions
        # which doesn't expose retrieval details
        sources: List[SourceChunk] = []
        
        return answer, sources


pageindex_handler = PageIndexHandler()

