import re

def _tokenize(text: str) -> list:
    return re.findall(r"[a-z0-9]+", text.lower())

def retrieve(query: str, chunks: list, top_k: int = 3) -> list:
    """
    Score each chunk by how many query words appear in it.
    Return the top_k highest scoring chunks.
    """
    query_tokens = _tokenize(query)

    scored = []
    for chunk in chunks:
        chunk_tokens = set(_tokenize(chunk["text"]))
        matches = sum(1 for t in query_tokens if t in chunk_tokens)
        score = matches / len(query_tokens) if query_tokens else 0.0

        if score > 0:
            scored.append({**chunk, "score": round(score, 4)})

    scored.sort(key=lambda c: c["score"], reverse=True)
    return scored[:top_k]