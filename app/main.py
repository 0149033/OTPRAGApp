import logging
from fastapi import FastAPI, HTTPException
from app.config import settings
from app.model import UploadRequest, UploadResponse, AskRequest, AskResponse, ChunkSource
from app.chunker import chunk_text
from app.vector_store import store_chunks, query_chunks
from app.llm import generate_answer

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = FastAPI(title="OTPRAG App", version="2.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/upload", response_model=UploadResponse)
def upload(request: UploadRequest):
    logger.info("Uploading doc_id=%s", request.doc_id)
    chunks = chunk_text(request.document, chunk_size=settings.chunk_size, chunk_overlap=settings.chunk_overlap)
    if not chunks:
        raise HTTPException(status_code=400, detail="Document could not be chunked")
    store_chunks(request.doc_id, chunks)
    return UploadResponse(doc_id=request.doc_id, chunks_stored=len(chunks))

@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    logger.info("Question: %s", request.question)
    top_k = request.top_k or settings.top_k

    relevant_chunks = query_chunks(request.question, top_k=top_k)

    if not relevant_chunks:
        raise HTTPException(status_code=404, detail="No relevant content found")

    context = "\n\n".join(c["text"] for c in relevant_chunks)

    try:
        answer = generate_answer(context, request.question)
    except Exception as e:
        logger.error("LLM call failed: %s", str(e))
        raise HTTPException(status_code=502, detail="LLM service unavailable")

    return AskResponse(
        answer=answer,
        sources=[
            ChunkSource(chunk_index=c["index"], score=c["score"], text=c["text"][:100])
            for c in relevant_chunks
        ]
    )
