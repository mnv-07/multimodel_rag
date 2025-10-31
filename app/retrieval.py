from sentence_transformers import SentenceTransformer
from app.database import collection

model = SentenceTransformer("all-MiniLM-L6-v2")

def query_docs(query, top_k=5):
    q_emb = model.encode(query).tolist()
    results = collection.query(query_embeddings=[q_emb], n_results=top_k)
    docs = results["documents"][0]
    metas = results["metadatas"][0]
    dists = results["distances"][0]
    out = []
    for i, doc in enumerate(docs):
        out.append({
            "text": doc,
            "source": metas[i]["filename"],
            "chunk": metas[i]["chunk"],
            "score": dists[i]
        })
    return {"query": query, "results": out}
