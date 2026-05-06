"""
Text chunking strategies for the Philosopher's Oracle RAG pipeline.

# TODO: Implement chunking strategies and run experiments in
#       notebooks/02_chunking_experiments.ipynb to determine which
#       strategy (and which chunk size / overlap) yields the best
#       retrieval precision for philosophical prose.
#
#       Chunking strategy matters enormously for RAG quality:
#       - Chunks too small  → lose context needed to understand an argument
#       - Chunks too large  → retrieved passages dilute relevance scores
#       - Wrong boundaries  → split mid-sentence, mid-argument, or mid-quote
#
#       Philosophical texts have unique properties:
#       - Very long sentences (Kant, Hegel)
#       - Numbered sections / aphorisms (Nietzsche, Wittgenstein)
#       - Dialogues (Plato) — speaker turns are natural boundaries
#       These properties make one-size-fits-all chunking unreliable.
"""

from __future__ import annotations

from enum import Enum


class ChunkingStrategy(Enum):
    """Available text chunking strategies."""

    FIXED = "fixed"          # Split on character count with overlap
    SENTENCE = "sentence"    # Split on sentence boundaries
    PARAGRAPH = "paragraph"  # Split on blank lines / paragraph breaks


def chunk_text(
    text: str,
    strategy: ChunkingStrategy = ChunkingStrategy.PARAGRAPH,
    chunk_size: int = 512,
    overlap: int = 64,
) -> list[str]:
    """Split *text* into chunks using the given *strategy*.

    Args:
        text: The cleaned body text of a philosophical work.
        strategy: One of :class:`ChunkingStrategy` — controls where
            chunk boundaries are placed.
        chunk_size: Target size of each chunk in characters (used by
            FIXED strategy and as a soft ceiling for SENTENCE/PARAGRAPH).
        overlap: Number of characters to repeat at the start of the next
            chunk so that context is not lost at boundaries.

    Returns:
        A list of non-empty string chunks.

    Raises:
        NotImplementedError: Until the strategy implementations are written.
    """
    raise NotImplementedError("chunk_text is not yet implemented")
