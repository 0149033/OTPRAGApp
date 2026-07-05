# OTPRAGApp

A production-grade RAG (Retrieval-Augmented Generation) API built with FastAPI, OpenAI, and ChromaDB.

Built as part of my transition from .NET/AWS backend engineering into AI engineering.

## What it does

Upload a document, ask questions about it. The API finds the most relevant parts of your document using semantic search and answers using only that context — with source citations.

```
POST /upload  →  chunk document → embed → store in ChromaDB
POST /ask     →  semantic search → LLM answers with citations
```

## Architecture

```
app/
├── main.py           # FastAPI endpoints (/upload, /ask, /health)
├── config.py         # Settings management (pydantic-settings)
├── model.py          # Request/response schemas
├── chunker.py        # Sentence-aware document chunking
├── embedder.py       # OpenAI embeddings + cosine similarity
├── vector_store.py   # ChromaDB storage and retrieval
└── llm.py            # OpenAI GPT-4o-mini answer generation
```

## Why sentence-aware chunking?

Character-based chunking cuts mid-sentence, which breaks embeddings:
```
❌ "...IAM policies and bucket polic"  ← useless chunk
✅ "Access to S3 resources is controlled using IAM policies and bucket policies."
```

Sentences stay intact so embeddings capture focused meaning.

## Semantic search vs keyword search

Phase 1 used keyword overlap — "restrict permissions" scored 0 against "IAM policies".
Phase 2 uses embeddings — same query scores 0.85 because the meaning matches.

## Stack

- **FastAPI** — API framework
- **OpenAI** — embeddings (`text-embedding-3-small`) + answers (`gpt-4o-mini`)
- **ChromaDB** — vector database for storing and querying embeddings
- **Pydantic** — request/response validation

## Setup

```bash
git clone https://github.com/yourusername/OTPRAGApp
cd OTPRAGApp
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Create a `.env` file:
```
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4o-mini
CHUNK_SIZE=300
CHUNK_OVERLAP=50
TOP_K=3
```

Run:
```bash
uvicorn app.main:app --port 9090
```

Open `http://127.0.0.1:9090/docs` for the interactive API.

## Usage

**Upload a document:**
```json
POST /upload
{
  "doc_id": "s3-docs",
  "document": "Amazon S3 is an object storage service..."
}
```

**Ask a question:**
```json
POST /ask
{
  "question": "How do I restrict permissions?"
}
```

**Response:**
```json
{
  "answer": "You can restrict permissions using IAM policies and bucket policies.",
  "sources": [
    {
      "chunk_index": 1,
      "score": 0.85,
      "text": "Access to S3 resources is controlled using IAM policies..."
    }
  ]
}
```

## Roadmap

- [ ] PDF and file upload support
- [ ] Eval harness to measure retrieval quality automatically
- [ ] Deploy to AWS Lambda
- [ ] Swap ChromaDB for pgvector on RDS for production scale
- [ ] Reranking for improved retrieval accuracy

## Why I built this

I'm a .NET/AWS backend engineer transitioning into AI engineering. This project demonstrates that AI engineering is backend engineering with a new dependency — the same patterns apply: separation of concerns, typed schemas, proper logging, config management, and thinking about production from day one.
