import re

def chunk_text(text: str, chunk_size: int = 500, chunk_overlap: int = 100) -> list:
    text = text.strip()
    if not text:
        return []

    # Split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)

    chunks = []
    current = []
    current_len = 0

    for sentence in sentences:
        sentence_len = len(sentence)

        if current_len + sentence_len > chunk_size and current:
            chunk_text_str = " ".join(current)
            chunks.append({
                "index": len(chunks),
                "text": chunk_text_str,
                "start": 0,
                "end": len(chunk_text_str)
            })
            # Keep last sentence for overlap
            overlap_sentences = []
            overlap_len = 0
            for s in reversed(current):
                if overlap_len + len(s) <= chunk_overlap:
                    overlap_sentences.insert(0, s)
                    overlap_len += len(s)
                else:
                    break
            current = overlap_sentences
            current_len = overlap_len

        current.append(sentence)
        current_len += sentence_len

    if current:
        chunk_text_str = " ".join(current)
        chunks.append({
            "index": len(chunks),
            "text": chunk_text_str,
            "start": 0,
            "end": len(chunk_text_str)
        })

    return chunks
