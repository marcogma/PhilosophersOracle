"""
Embedding generation and vector store management.

# TODO: Implement using sentence-transformers for local embedding generation
#       and ChromaDB as the persistent vector store.
#
#       Candidate models to benchmark:
#         - all-MiniLM-L6-v2    (fast, 384-dim, good baseline)
#         - all-mpnet-base-v2   (slower, 768-dim, higher quality)
#         - multi-qa-MiniLM-L6  (tuned for Q&A retrieval tasks)
#
#       ChromaDB notes:
#         - Use a persistent client so the index survives restarts
#         - Store author + filename as metadata for source attribution
#         - Default collection name: "philosophers"
"""

from __future__ import annotations

from pathlib import Path


def generate_embeddings(chunks: list[str], model_name: str = "all-MiniLM-L6-v2") -> list[list[float]]:
    """Generate dense vector embeddings for a list of text chunks.

    Args:
        chunks: List of text strings to embed.
        model_name: Name of the sentence-transformers model to use.

    Returns:
        A list of embedding vectors, one per chunk, each a list of floats.

    Raises:
        NotImplementedError: Until the implementation is written.
    """
    raise NotImplementedError("generate_embeddings is not yet implemented")


def store_embeddings(
    chunks: list[str],
    embeddings: list[list[float]],
    metadatas: list[dict],
    persist_dir: Path,
    collection_name: str = "philosophers",
) -> None:
    """Persist chunks and their embeddings into a ChromaDB collection.

    Args:
        chunks: The original text chunks (stored as documents).
        embeddings: Corresponding embedding vectors from :func:`generate_embeddings`.
        metadatas: One metadata dict per chunk — should include at minimum
            ``author`` and ``filename`` for source attribution.
        persist_dir: Directory where ChromaDB will write its on-disk files.
        collection_name: Name of the ChromaDB collection to create or append to.

    Raises:
        NotImplementedError: Until the implementation is written.
    """
    raise NotImplementedError("store_embeddings is not yet implemented")
