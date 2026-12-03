from sentence_transformers import CrossEncoder

reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L6-v2')

def retrieve_with_rerank(question,db, top_k=3):
    candidates = db.similarity_search(question, k=25)
    pairs = [(question, c.page_content) for c in candidates]
    scores = reranker.predict(pairs)
    return [c for _, c in sorted(zip(scores, candidates),reverse=True)[:top_k]]
