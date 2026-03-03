from pathlib import Path
from typing import Dict, Any, List, Optional
import time

from pageindex import PageIndexClient

from ..config.settings import settings


class PageIndexService:
    def __init__(self, api_key: str, base_url: str):
        self.client = PageIndexClient(api_key=api_key)

    def create_document(self, file_path: Path, display_name: str) -> str:
        with file_path.open("rb") as f:
            doc = self.client.submit_document(str(file_path))
        return doc.get("doc_id") or doc.get("id")

    def start_tree_build(self, pi_doc_id: str) -> str:
        # Tree building is automatic with submit_document
        return pi_doc_id

    def wait_until_ready(self, pi_doc_id: str, timeout_seconds: int = 600) -> bool:
        start = time.time()
        while time.time() - start < timeout_seconds:
            try:
                status = self.client.get_document(pi_doc_id)
                if status.get("status") == "completed":
                    return True
            except Exception:
                pass
            time.sleep(5)
        return False

    def submit_query(
        self,
        pi_doc_id: str,
        query: str,
        thinking: bool = False,
    ) -> Dict[str, Any]:
        messages = [{"role": "user", "content": query}]
        response = self.client.chat_completions(
            messages=messages,
            doc_id=pi_doc_id
        )
        return response

    def wait_for_retrieval(self, retrieval_job_id: str, timeout_seconds: int = 120) -> Optional[Dict[str, Any]]:
        # Chat completions are synchronous
        return None


pageindex_service = PageIndexService(
    api_key=settings.pageindex_api_key,
    base_url=settings.pageindex_base_url,
)

