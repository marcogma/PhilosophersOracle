"""
Philosopher's Oracle — Streamlit UI

Run with:
    streamlit run app/main.py
"""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

# Allow imports from src/ when running from the project root or the app/ dir
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ingestion import RAW_DIR, load_all_books

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------

st.set_page_config(
    page_title="Philosopher's Oracle",
    page_icon="🏛️",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Sidebar — loaded books
# ---------------------------------------------------------------------------

with st.sidebar:
    st.header("Library")
    try:
        books = load_all_books()
        if books:
            for book in books:
                st.markdown(f"- **{book['author']}** — `{book['filename']}`")
        else:
            st.info("No books loaded yet.\n\nAdd `.txt` files to `data/raw/`.")
    except FileNotFoundError:
        st.warning("`data/raw/` directory not found.")

    st.divider()
    st.caption("Philosopher's Oracle · Work in progress")

# ---------------------------------------------------------------------------
# Main panel
# ---------------------------------------------------------------------------

st.title("Philosopher's Oracle")
st.markdown(
    "_A RAG system that answers questions across philosophy's greatest works, "
    "with source attribution and contradiction detection._"
)

st.divider()

query = st.text_input(
    "Ask the Oracle",
    placeholder="e.g. What do Plato and Nietzsche disagree about regarding justice?",
)

if query:
    with st.spinner("Consulting the philosophers…"):
        # TODO: wire up the full pipeline once implemented
        st.info(
            "**Pipeline not yet connected.**\n\n"
            "Once `retrieval.py` and `generation.py` are implemented, "
            "this area will show the answer, cited sources, and any "
            "detected contradictions between philosophers."
        )

        # Placeholder response layout
        col_answer, col_sources = st.columns([2, 1])
        with col_answer:
            st.subheader("Answer")
            st.markdown("_(answer will appear here)_")

        with col_sources:
            st.subheader("Sources")
            st.markdown("_(retrieved passages will appear here)_")

        st.subheader("Contradictions detected")
        st.markdown("_(contradiction analysis will appear here)_")
