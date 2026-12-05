from rag_app.ingestion.chunking import load_chunks


def get_return_policy(product_id: str) -> str | None:
    for chunk in load_chunks():
        if chunk["product_id"] == product_id and chunk["section"] == "Return policy":
            return chunk["text"]
    return None