import logging
import chromadb
from app.embedder import embed_text

logger = logging.getLogger(__name__)

chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="documents")

def store_chunks(doc_id: str, chunks: list) -> None:
    logger.info("Storing %d chunks for doc_id=%s", len(chunks), doc_id)
    for chunk in chunks:
        print(f"  Storing chunk {chunk['index']}: {chunk['text'][:60]}...")
    collection.add(
        ids=[f"{doc_id}_{chunk['index']}" for chunk in chunks],
        embeddings=[embed_text(chunk["text"]) for chunk in chunks],
        documents=[chunk["text"] for chunk in chunks],
        metadatas=[{"doc_id": doc_id, "chunk_index": chunk["index"]} for chunk in chunks]
    )
    print(f"  Stored {len(chunks)} chunks in ChromaDB")

def query_chunks(question: str, top_k: int = 3) -> list:
    logger.info("Querying ChromaDB for question=%s", question)
    question_embedding = embed_text(question)
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k
    )
    chunks = []
    for i, doc in enumerate(results["documents"][0]):
        score = round(1 - results["distances"][0][i], 4)
        print(f"  Result {i}: score={score} | {doc[:60]}...")
        chunks.append({
            "index": results["metadatas"][0][i]["chunk_index"],
            "text": doc,
            "score": score
        })
    return chunks