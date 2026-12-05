import chromadb

from rag_app.core.config import settings


def get_collection():
    client = chromadb.PersistentClient(path=str(settings.chroma_dir))
    return client.get_or_create_collection(
        settings.collection_name, metadata={"hnsw:space": "cosine"}
    )


def search(question: str, product_id: str | None = None, k: int = 3) -> None:
    where = {"product_id": product_id} if product_id else None
    result = get_collection().query(query_texts=[question], n_results=k, where=where)
    print(f"\nQuestion: {question}  (filter: {product_id})")
    for meta, distance in zip(result["metadatas"][0], result["distances"][0]):
        print(f"  {distance:.3f}  {meta['product_id']}  {meta['section']}")


if __name__ == "__main__":
    search("Can I return the earbuds?")
    search("noise cancelling headphones")