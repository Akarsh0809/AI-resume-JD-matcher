
import re

from functools import lru_cache
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


@lru_cache(maxsize=1)
def get_embedding_model():
    """Load and reuse the pretrained embedding model."""
    return SentenceTransformer("all-MiniLM-L6-v2")


def retrieve_evidence(
    resume_text: str, skill: str, top_k: int = 5
) -> list[str]:
    """Retrieve evidence using keyword and semantic search."""

    # Split the resume into individual lines.
    chunks = [
        line.strip()
        for line in resume_text.splitlines()
        if line.strip()
    ]

    if not chunks or top_k <= 0:
        return []

    # Step 1: Find exact keyword matches.
    keywords = re.findall(r"\w+", skill.lower())

    keyword_matches = []

    for chunk in chunks:

        # Extract words from each resume line.
        chunk_words = set(re.findall(r"\w+", chunk.lower()))

        # Check whether all skill keywords are present.
        if keywords and all(
            word in chunk_words for word in keywords
        ):
            keyword_matches.append(chunk)

    # Step 2: Perform semantic search.
    model = get_embedding_model()

    resume_embeddings = model.encode(chunks)
    skill_embedding = model.encode([skill])

    scores = cosine_similarity(
        skill_embedding, resume_embeddings
    )[0]

    ranked_indices = scores.argsort()[::-1]

    semantic_matches = [
        chunks[index]
        for index in ranked_indices[:top_k]
    ]

    # Step 3: Combine keyword and semantic matches.
    combined = keyword_matches + semantic_matches

    # Remove duplicates while preserving their order.
    unique_matches = list(dict.fromkeys(combined))

    return unique_matches[:top_k]
