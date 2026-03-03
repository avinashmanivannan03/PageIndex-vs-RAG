import json
from pathlib import Path
from typing import Dict, Any, Optional

from ..config.settings import settings
from ..utils.id_utils import generate_doc_id


class StorageService:
    def __init__(self, base_dir: Path):
        self.base_dir = base_dir
        self.index_file = self.base_dir / "documents_index.json"
        self.base_dir.mkdir(parents=True, exist_ok=True)
        if not self.index_file.exists():
            self._write_index({})

    def _read_index(self) -> Dict[str, Any]:
        if not self.index_file.exists():
            return {}
        with self.index_file.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _write_index(self, data: Dict[str, Any]) -> None:
        with self.index_file.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def create_document_record(self, filename: str, raw_path: Path) -> str:
        index = self._read_index()
        doc_id = generate_doc_id()
        index[doc_id] = {
            "doc_id": doc_id,
            "filename": filename,
            "raw_path": str(raw_path),
            "traditional_ready": False,
            "pageindex_ready": False,
            "pageindex_doc_id": None,
        }
        self._write_index(index)
        return doc_id

    def mark_traditional_ready(self, doc_id: str) -> None:
        index = self._read_index()
        if doc_id in index:
            index[doc_id]["traditional_ready"] = True
            self._write_index(index)

    def mark_pageindex_ready(self, doc_id: str, pi_doc_id: str) -> None:
        index = self._read_index()
        if doc_id in index:
            index[doc_id]["pageindex_ready"] = True
            index[doc_id]["pageindex_doc_id"] = pi_doc_id
            self._write_index(index)

    def get_document(self, doc_id: str) -> Optional[Dict[str, Any]]:
        index = self._read_index()
        return index.get(doc_id)

    def get_status(self, doc_id: str) -> Optional[Dict[str, Any]]:
        return self.get_document(doc_id)


storage_service = StorageService(settings.storage_dir)

