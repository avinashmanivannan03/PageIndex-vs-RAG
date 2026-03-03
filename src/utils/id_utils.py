import uuid


def generate_doc_id() -> str:
    return f"doc_{uuid.uuid4().hex[:16]}"


def generate_query_id() -> str:
    return f"query_{uuid.uuid4().hex[:16]}"
