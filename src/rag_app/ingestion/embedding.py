from rag_app.ingestion.chunking import load_chunks
from rag_app.retrieval.vector_store import get_collection


def build_index() -> int:
    chunks = load_chunks()
    collection = get_collection()
    collection.upsert(
        ids=[f"{c['product_id']}-{c['section']}" for c in chunks],
        documents=[c["text"] for c in chunks],
        metadatas=[
            {"product_id": c["product_id"], "section": c["section"]} for c in chunks
        ],
    )
    return collection.count()


if __name__ == "__main__":
    print("Chunks stored:", build_index())