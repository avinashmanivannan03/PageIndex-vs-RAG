from typing import List, Literal, Optional
from pydantic import BaseModel


BackendType = Literal["traditional", "pageindex"]


class DocumentUploadResponse(BaseModel):
    doc_id: str
    filename: str


class SourceChunk(BaseModel):
    backend: BackendType
    doc_id: str
    location: str
    score: Optional[float] = None
    preview: Optional[str] = None


class QueryRequest(BaseModel):
    doc_id: str
    query: str
    backend: BackendType
    thinking: Optional[bool] = False


class QueryResponse(BaseModel):
    query_id: str
    doc_id: str
    backend: BackendType
    answer: str
    sources: List[SourceChunk]


class DocumentStatus(BaseModel):
    doc_id: str
    traditional_ready: bool
    pageindex_ready: bool

