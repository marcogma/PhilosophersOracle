# Philosopher's Oracle

A Retrieval-Augmented Generation (RAG) system that answers questions across philosophy's greatest works, with source attribution and contradiction detection.

## Research Question

> **Can a RAG system reason about contradictions between philosophers rather than just retrieving passages?**

Most RAG systems surface relevant passages and stop there. This project investigates whether a system can go further — detecting when two philosophers hold opposing views on the same question, explaining *why* they disagree, and presenting both positions with proper attribution.

## Architecture

```
                        ┌─────────────────────────────────────────┐
                        │            Philosopher's Oracle          │
                        └─────────────────────────────────────────┘

  ┌──────────┐    ┌────────────┐    ┌─────────────┐    ┌──────────────┐
  │ Raw Texts│───▶│ Ingestion  │───▶│  Chunking   │───▶│  Embeddings  │
  │ (data/)  │    │(ingestion) │    │ (chunking)  │    │(embeddings)  │
  └──────────┘    └────────────┘    └─────────────┘    └──────┬───────┘
                                                              │
                                                              ▼
  ┌──────────┐    ┌────────────┐    ┌─────────────┐    ┌──────────────┐
  │  Answer  │◀───│ Generation │◀───│  Retrieval  │◀───│  ChromaDB    │
  │ + Sources│    │(generation)│    │ (retrieval) │    │  Vector DB   │
  └──────────┘    └────────────┘    └─────────────┘    └──────────────┘
        │                                │
        │         ┌──────────────────────┘
        ▼         ▼
  ┌─────────────────────┐    ┌──────────────────────────┐
  │ Contradiction Check │    │  Evaluation (RAGAS)      │
  │  (generation.py)    │    │  Faithfulness, Precision │
  └─────────────────────┘    └──────────────────────────┘

  ┌─────────────────────────────────────────────────────┐
  │                 Streamlit UI (app/)                  │
  └─────────────────────────────────────────────────────┘
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/philosophers-oracle.git
cd philosophers-oracle
```

### 2. Create and activate virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

```bash
cp .env.example .env
# Edit .env and add your API keys
```

### 5. Add source texts

Place `.txt` files in `data/raw/` using the naming convention:

```
author_title.txt
# e.g. plato_republic.txt, nietzsche_beyond-good-and-evil.txt
```

Project Gutenberg plain-text files work out of the box — the ingestion pipeline strips headers and footers automatically.

### 6. Run the ingestion pipeline

```bash
python src/ingestion.py
```

### 7. Launch the Streamlit app

```bash
streamlit run app/main.py
```

### 8. Explore the notebooks

```bash
jupyter notebook notebooks/
```

## Project Layout

```
philosophers-oracle/
├── data/
│   ├── raw/            # Source .txt files (git-ignored)
│   └── processed/      # Chunked, cleaned data
├── notebooks/          # Exploration and evaluation notebooks
├── src/
│   ├── ingestion.py    # Load and clean raw texts
│   ├── chunking.py     # Split texts into chunks
│   ├── embeddings.py   # Generate and store embeddings
│   ├── retrieval.py    # Query the vector store
│   ├── generation.py   # LLM answer generation + contradiction detection
│   └── evaluation.py   # RAGAS-based evaluation
├── app/
│   └── main.py         # Streamlit interface
├── tests/
│   └── test_retrieval.py
└── notes/              # Research notes and experiment logs
```

## Tech Stack

| Layer | Tool |
|---|---|
| Vector store | ChromaDB |
| Embeddings | sentence-transformers |
| LLM (local) | Ollama |
| LLM (API) | OpenAI |
| RAG framework | LangChain |
| Evaluation | RAGAS |
| UI | Streamlit |

## Project Status

**Work in progress.**

- [x] Project structure and ingestion pipeline
- [ ] Chunking strategy experiments (notebooks/02)
- [ ] Embedding generation and ChromaDB indexing
- [ ] Retrieval pipeline (dense + sparse)
- [ ] Answer generation with source attribution
- [ ] Contradiction detection module
- [ ] RAGAS evaluation harness
- [ ] Streamlit UI
