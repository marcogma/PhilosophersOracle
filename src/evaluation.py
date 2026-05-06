"""
RAG evaluation using the RAGAS framework.

# TODO: Implement the evaluation harness.
#
#       Reference: Es et al. (2023) "RAGAS: Automated Evaluation of
#       Retrieval Augmented Generation"  https://arxiv.org/abs/2309.15217
#
#       RAGAS metrics to track:
#         - faithfulness:        Does the answer follow from the retrieved context?
#         - answer_relevancy:    Does the answer address the question?
#         - context_precision:   Are the top-k chunks actually relevant?
#         - context_recall:      Does the retrieved set cover the gold answer?
#
#       Build a small gold evaluation set (20–50 Q&A pairs with known
#       source passages) and run this against each chunking/retrieval
#       configuration to pick the best setup objectively.
"""

from __future__ import annotations

from pathlib import Path


def evaluate_retrieval(
    questions: list[str],
    ground_truths: list[str],
    pipeline_fn,
    output_path: Path | None = None,
) -> dict:
    """Run RAGAS evaluation over a set of question / ground-truth pairs.

    Args:
        questions: List of evaluation questions.
        ground_truths: Corresponding reference answers (one per question).
        pipeline_fn: A callable that accepts a question string and returns
            the same dict structure as :func:`generation.generate_answer`.
        output_path: If provided, write the evaluation results as a CSV
            to this path for later analysis.

    Returns:
        A dict mapping RAGAS metric names to their mean scores, e.g.::

            {
                "faithfulness": 0.82,
                "answer_relevancy": 0.76,
                "context_precision": 0.71,
                "context_recall": 0.68,
            }

    Raises:
        NotImplementedError: Until the implementation is written.
    """
    raise NotImplementedError("evaluate_retrieval is not yet implemented")
