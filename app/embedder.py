import numpy as np
import logging
from openai import OpenAI
from app.config import settings

logger = logging.getLogger(__name__)
client = OpenAI(api_key=settings.openai_api_key)

def embed_text(text: str) -> np.ndarray:
    """Generates an embedding for the given text using OpenAI's embedding model."""
    logger.info("calling OpenAI API to generate embedding")
    try:
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text
        )
        logger.info("OpenAI API embedding response received")
        return np.array(response.data[0].embedding)
    except Exception as e:
        logger.error(f"Error generating embedding: {e}")
        raise
def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    """Calculates the cosine similarity between two vectors."""
    if np.linalg.norm(vec1) == 0 or np.linalg.norm(vec2) == 0:
        return 0.0
    return float(np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2)))