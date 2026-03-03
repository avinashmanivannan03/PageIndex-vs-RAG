from typing import List, Tuple, Dict, Any
from pathlib import Path

import faiss
import numpy as np

from langchain_community.embeddings import HuggingFaceEmbeddings

from ..config.settings import settings


class EmbeddingsService:
    def __init__(self, base_dir: Path):
        self.base_dir = base_dir
        self.base_dir.mkdir(parents=True, exist_ok=True)
        
        self._emb_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def _get_index_paths(self, doc_id: str) -> Tuple[Path, Path]:
        index_path = self.base_dir / f"{doc_id}_index.faiss"
        meta_path = self.base_dir / f"{doc_id}_meta.json"
        return index_path, meta_path

    def embed_texts(self, texts: List[str]) -> np.ndarray:
        vectors = self._emb_model.embed_documents(texts)
        return np.array(vectors, dtype="float32")

    def build_index(self, doc_id: str, chunks: List[str]) -> None:
        import json

        index_path, meta_path = self._get_index_paths(doc_id)
        vectors = self.embed_texts(chunks)
        dim = vectors.shape[1]
        index = faiss.IndexFlatL2(dim)
        index.add(vectors)
        faiss.write_index(index, str(index_path))

        meta = {
            "doc_id": doc_id,
            "chunks": chunks,
        }
        with meta_path.open("w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2)

    def search(self, doc_id: str, query: str, k: int = 5) -> List[Tuple[int, float]]:
        import json

        index_path, meta_path = self._get_index_paths(doc_id)
        if not index_path.exists() or not meta_path.exists():
            return []

        index = faiss.read_index(str(index_path))
        with meta_path.open("r", encoding="utf-8") as f:
            meta = json.load(f)
        chunks = meta["chunks"]

        query_vec = self.embed_texts([query])
        scores, ids = index.search(query_vec, k)
        results = []
        for idx, score in zip(ids[0], scores[0]):
            if int(idx) < 0 or int(idx) >= len(chunks):
                continue
            results.append((int(idx), float(score)))
        return results

    def load_chunks(self, doc_id: str) -> List[str]:
        import json

        _, meta_path = self._get_index_paths(doc_id)
        if not meta_path.exists():
            return []
        with meta_path.open("r", encoding="utf-8") as f:
            meta = json.load(f)
        return meta["chunks"]


embeddings_service = EmbeddingsService(settings.storage_dir / "faiss")

