
from rag_app.retrieval.vector_store import get_collection


#from rag_app.ingestion.chunking import load_chunks
# def get_return_policy(product_id: str) -> str | None:
#    for chunk in load_chunks():
#        if chunk["product_id"] == product_id and chunk["section"] == "Return policy":
#            return chunk["text"]
#    return None


def get_return_policy(product_id: str) -> str | None:
    result = get_collection().query(
        query_texts=["return policy: returnable, return window, conditions"],
        n_results=1,
        where={"$and": [{"product_id": product_id}, {"section": "Return policy"}]},
    )
    documents = result["documents"][0]
    return documents[0] if documents else None