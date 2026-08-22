from core.vectorstore import get_collection

def search(query, k=3, category=None):
    collection = get_collection()
    where = {"category": category} if category else None
    results = collection.query(query_texts=[query], n_results=k, where=where)

    passages = []
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        reference = meta.get("reference") or f"page {meta.get('page', '?')}"
        passages.append({
            "text": doc,
            "source": meta.get("source"),
            "category": meta.get("category"),
            "reference": reference
        })
    return passages