"""
Ingestion pipeline for loading and cleaning philosophical texts.

Expects plain-text files in data/raw/ named with the convention:
    author_title.txt  (e.g. plato_republic.txt)

Project Gutenberg files are handled automatically — headers and footers
between the standard marker lines are stripped before processing.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import TypedDict

# ---------------------------------------------------------------------------
# Types
# ---------------------------------------------------------------------------

class BookRecord(TypedDict):
    text: str
    filename: str
    author: str
    num_chars: int


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

RAW_DIR = Path(__file__).parent.parent / "data" / "raw"
PROCESSED_DIR = Path(__file__).parent.parent / "data" / "processed"

_GUTENBERG_START = re.compile(
    r"\*\*\*\s*START OF (?:THIS |THE )?PROJECT GUTENBERG",
    re.IGNORECASE,
)
_GUTENBERG_END = re.compile(
    r"\*\*\*\s*END OF (?:THIS |THE )?PROJECT GUTENBERG",
    re.IGNORECASE,
)


# ---------------------------------------------------------------------------
# Core functions
# ---------------------------------------------------------------------------

def strip_gutenberg_boilerplate(raw: str) -> str:
    """Remove Project Gutenberg header and footer from a raw text string.

    Looks for the standard ``*** START OF ... PROJECT GUTENBERG`` and
    ``*** END OF ... PROJECT GUTENBERG`` marker lines and returns only
    the content between them.  If neither marker is found the original
    string is returned unchanged so non-Gutenberg files pass through
    safely.

    Args:
        raw: The full contents of a .txt file as a single string.

    Returns:
        The cleaned body text with leading/trailing whitespace stripped.
    """
    start_match = _GUTENBERG_START.search(raw)
    end_match = _GUTENBERG_END.search(raw)

    if start_match and end_match:
        # Advance past the start marker line
        body_start = raw.index("\n", start_match.start()) + 1
        body_end = end_match.start()
        return raw[body_start:body_end].strip()

    return raw.strip()


def extract_author(filename: str) -> str:
    """Derive an author name from a filename following the author_title.txt convention.

    The author segment is everything before the first underscore, with
    hyphens replaced by spaces and each word title-cased.

    Examples::

        "plato_republic.txt"                  -> "Plato"
        "nietzsche_beyond-good-and-evil.txt"  -> "Nietzsche"
        "kant_critique-of-pure-reason.txt"    -> "Kant"

    Args:
        filename: The bare filename (stem + suffix), not a full path.

    Returns:
        A human-readable author name string.
    """
    stem = Path(filename).stem          # drop .txt
    author_slug = stem.split("_")[0]    # take segment before first _
    return author_slug.replace("-", " ").title()


def remove_footnotes(text: str) -> str:
    """Remove footnotes from text using regex pattern matching.

    Removes all text enclosed in square brackets starting with "Footnote:"
    or "Footnote" (case-insensitive). Handles multi-line footnotes.

    Examples::

        "[Footnote: See page 42]" -> ""
        "This is text[Footnote: _La Philosophie_, by Author]here" -> "This is texthere"
        

    Args:
        text: The body text potentially containing footnotes.

    Returns:
        The cleaned text with all footnotes removed.
    """
    # Pattern matches [Footnote: ... ] with any content including newlines
    # Uses non-greedy matching (.*?) to stop at the first closing bracket
    pattern = r"\[[Ff]ootnote:.*?\]"
    return re.sub(pattern, "", text, flags=re.DOTALL|re.IGNORECASE)

def remove_underscore_italics(text: str) -> str:
    """Remove underscore italics
    """
    # Pattern matches [Footnote: ... ] with any content including newlines
    # Uses non-greedy matching (.*?) to stop at the first closing bracket
    text = re.sub(r'_([^_]+)_', r'\1', text)
    return text


def load_book(path: Path) -> BookRecord:
    """Load a single .txt file and return a BookRecord dict.

    Reads the file, strips any Project Gutenberg boilerplate, removes
    footnotes, and packages the result with metadata derived from the filename.

    Args:
        path: Absolute or relative path to the .txt file.

    Returns:
        A :class:`BookRecord` with keys ``text``, ``filename``,
        ``author``, and ``num_chars``.

    Raises:
        FileNotFoundError: If *path* does not exist.
        UnicodeDecodeError: If the file is not valid UTF-8.
    """
    raw = path.read_text(encoding="utf-8", errors="replace")
    text = strip_gutenberg_boilerplate(raw)
    text = remove_footnotes(text)
    text = remove_underscore_italics(text)
    author = extract_author(path.name)

    return BookRecord(
        text=text,
        filename=path.name,
        author=author,
        num_chars=len(text),
    )


def process_raw_text(raw_path: Path, output_dir: Path = PROCESSED_DIR) -> Path:
    """Read a raw text file and save it to the processed directory.

    Reads the raw text file and saves it to the processed directory.
    Additional cleaning steps can be added to this pipeline later.

    Args:
        raw_path: Absolute or relative path to the raw .txt file.
        output_dir: Directory where processed files will be saved.
                   Defaults to ``data/processed/`` relative to the project root.

    Returns:
        The Path to the saved processed file.

    Raises:
        FileNotFoundError: If *raw_path* does not exist.
        UnicodeDecodeError: If the file is not valid UTF-8.
    """
    # Ensure output directory exists
    output_dir.mkdir(parents=True, exist_ok=True)

    # Read raw text
    raw = raw_path.read_text(encoding="utf-8", errors="replace")

    # For now, just pass through the raw text (cleaning blocks to be added later)
    processed_text = raw

    # Save to processed directory with same filename
    output_path = output_dir / raw_path.name
    output_path.write_text(processed_text, encoding="utf-8")

    return output_path



def load_all_books(directory: Path = RAW_DIR) -> list[BookRecord]:
    """Load every .txt file found in *directory* and return a list of BookRecords.

    Files are processed in alphabetical order so results are deterministic
    across runs.  Non-.txt files are silently ignored.

    Args:
        directory: Path to the folder containing raw .txt files.
                   Defaults to ``data/raw/`` relative to the project root.

    Returns:
        A list of :class:`BookRecord` dicts, one per .txt file found.
        Returns an empty list if the directory contains no .txt files.

    Raises:
        FileNotFoundError: If *directory* does not exist.
    """
    if not directory.exists():
        raise FileNotFoundError(f"Raw data directory not found: {directory}")

    txt_files = sorted(directory.glob("*.txt"))
    return [load_book(p) for p in txt_files]


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

def _print_summary(books: list[BookRecord]) -> None:
    """Print a human-readable summary table of loaded and cleaned books."""
    if not books:
        print("No .txt files found in data/raw/")
        print("Add files named  author_title.txt  (e.g. plato_republic.txt)")
        return

    col_w = {"author": 20, "chars": 12, "filename": 40}
    header = (
        f"{'Author':<{col_w['author']}}"
        f"{'Chars (cleaned)':>{col_w['chars']}}"
        f"  {'Filename':<{col_w['filename']}}"
    )
    divider = "-" * len(header)

    print(f"\nLoaded and cleaned {len(books)} book(s) from data/raw/\n")
    print(header)
    print(divider)
    for book in books:
        print(
            f"{book['author']:<{col_w['author']}}"
            f"{book['num_chars']:>{col_w['chars']},}"
            f"  {book['filename']:<{col_w['filename']}}"
        )
    print(divider)
    total = sum(b["num_chars"] for b in books)
    print(f"{'TOTAL':<{col_w['author']}}{total:>{col_w['chars']},}\n")
    print("✓ Footnotes removed from all texts")


if __name__ == "__main__":
    try:
        books = load_all_books()
    except FileNotFoundError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    # Save cleaned books to processed directory
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    for book in books:
        output_path = PROCESSED_DIR / book["filename"]
        output_path.write_text(book["text"], encoding="utf-8")

    _print_summary(books)
    print(f"✓ Saved {len(books)} processed book(s) to data/processed/")
