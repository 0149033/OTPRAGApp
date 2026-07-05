import re

text = "Amazon S3 is an object storage service provided by AWS. You can store files called objects inside containers called buckets. Each bucket has a unique name globally. S3 is highly durable storing data across multiple facilities. You can host static websites on S3 by enabling website hosting on the bucket. Access to S3 resources is controlled using IAM policies and bucket policies."

chunk_size = 300
chunk_overlap = 50

sentences = re.split(r'(?<=[.!?])\s+', text)
print("SENTENCES:")
for i, s in enumerate(sentences):
    print(f"  S{i+1} ({len(s)} chars): {s}")

chunks = []
current = []
current_len = 0

for sentence in sentences:
    sentence_len = len(sentence)
    print(f"\nProcessing: ({sentence_len} chars) {sentence[:50]}")
    print(f"  current_len={current_len}, would be={current_len + sentence_len}")

    if current_len + sentence_len > chunk_size and current:
        print(f"  >>> SAVING CHUNK {len(chunks)}")
        chunk_text_str = " ".join(current)
        chunks.append({"index": len(chunks), "text": chunk_text_str})
        current = []
        current_len = 0

    current.append(sentence)
    current_len += sentence_len
    print(f"  Added. current has {len(current)} sentences, total_len={current_len}")

if current:
    chunks.append({"index": len(chunks), "text": " ".join(current)})

print("\nFINAL CHUNKS:")
for c in chunks:
    print(f"  Chunk {c['index']}: {c['text']}")
