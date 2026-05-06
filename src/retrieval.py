"""
Retrieval module — query the vector store for relevant passages.

# TODO: Implement and experiment with retrieval strategies.
#
#       Dense vs sparse retrieval tradeoff:
#         Dense (vector similarity, e.g. ChromaDB cosine search):
#           + Captures semantic similarity — finds "justice" when query says "fairness"
#           - Struggles with exact rare terms (proper names, technical vocabulary)
#           - Expensive at scale without ANN indexes
#
#         Sparse (BM25 / keyword):
#           + Excellent recall for exact philosophical terms (e.g. "Categorical Imperative")
#           - Misses paraphrases and synonyms
#
#         Hybrid (RRF — Reciprocal Rank Fusion):
#           + Best of both; re-ranks by combining dense and sparse scores
#           - More complex to set up; two indexes to maintain
#
#       Start with dense-only, add BM25 hybrid in a later notebook iteration.
"""

from __future__ import annotations


def retrieve(
    query: str,
    collection_name: str = "philosophers",
    top_k: int = 5,
) -> list[dict]:
    """Retrieve the *top_k* most relevant chunks for *query*.

    Args:
        query: The user's natural-language question.
        collection_name: ChromaDB collection to search.
        top_k: Number of chunks to return.

    Returns:
        A list of dicts, each containing at minimum:
            - ``text`` (str): The chunk text.
            - ``author`` (str): Author attribution.
            - ``filename`` (str): Source filename.
            - ``score`` (float): Similarity score (higher is more relevant).

    Raises:
        NotImplementedError: Until the implementation is written.
    """
    raise NotImplementedError("retrieve is not yet implemented")
