import logging
from app.embedder import embed_text, cosine_similarity

logger = logging.getLogger(__name__)

def embed_chunks(chunks: list) -> list:
    logger.info("Embedding %d chunks", len(chunks))
    for chunk in chunks:
        chunk["embedding"] = embed_text(chunk["text"])
    return chunks

def retrieve(question: str, chunks: list, top_k: int = 3) -> list:
    logger.info("Embedding the question for retrieval")
    question_embedding = embed_text(question)

    scored_chunks = []
    for chunk in chunks:
        if "embedding" not in chunk:
            chunk["embedding"] = embed_text(chunk["text"])
        score = cosine_similarity(question_embedding, chunk["embedding"])
        scored_chunks.append({**chunk, "score": round(float(score), 4)})

    scored_chunks.sort(key=lambda x: x["score"], reverse=True)
    logger.info("Retrieved top %d relevant chunks", top_k)
    return scored_chunks[:top_k]
