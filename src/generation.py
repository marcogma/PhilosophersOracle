"""
Answer generation with source attribution and contradiction detection.

# TODO: Implement the generation pipeline.
#
#       Contradiction detection hook:
#         After retrieval, group chunks by author. If the top-k results
#         contain passages from two or more authors, prompt the LLM with
#         a structured "compare and contrast" template that explicitly asks
#         it to:
#           1. Summarise each philosopher's position.
#           2. Identify the specific point(s) of disagreement.
#           3. Explain the underlying reason for the divergence (e.g.
#              different metaphysical commitments, different definitions
#              of key terms, different historical contexts).
#
#         This is the core research contribution of the project — most RAG
#         systems stop at retrieval; this one reasons across authors.
"""

from __future__ import annotations


def generate_answer(
    query: str,
    retrieved_chunks: list[dict],
    model: str = "gpt-4o-mini",
    detect_contradictions: bool = True,
) -> dict:
    """Generate a grounded answer from *retrieved_chunks* for *query*.

    Args:
        query: The user's question.
        retrieved_chunks: Output of :func:`retrieval.retrieve` — list of
            dicts with ``text``, ``author``, ``filename``, and ``score``.
        model: LLM model identifier (OpenAI model name or Ollama model tag).
        detect_contradictions: When ``True``, run the contradiction-detection
            prompt if chunks from multiple authors are present.

    Returns:
        A dict with keys:
            - ``answer`` (str): The generated answer text.
            - ``sources`` (list[dict]): Attribution metadata for cited chunks.
            - ``contradictions`` (list[dict] | None): Detected contradictions,
              or ``None`` if detection was skipped or none were found.

    Raises:
        NotImplementedError: Until the implementation is written.
    """
    raise NotImplementedError("generate_answer is not yet implemented")
