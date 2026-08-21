from core.rag import search

query = "How do I apply for RTI?"
results = search(query, k=3)

for r in results:
    print(f"[{r['source']} — page {r['page']}]")
    print(r['text'][:200])
    print("---")