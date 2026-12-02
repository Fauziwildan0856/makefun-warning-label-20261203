"""Warning label for the box of a human being.

Running this script writes one plain-text warning label to
``entry.txt`` inside the output directory. The output directory comes
from the ``MAKEFUN_OUTPUT_DIR`` environment variable and falls back to
``output`` when the variable is not set.

The label is a single sentence of 116 characters and 16 words, which
fits the competition gate of 1-180 characters and at most 25 words.

Only the Python standard library is used.
"""

import os
from pathlib import Path

LABEL = (
    "WARNING: This human reads the instructions, "
    "skips the instructions, "
    "then blames the instructions when nothing works."
)

MAX_CHARS = 180
MAX_WORDS = 25


def check_gate(text: str) -> None:
    """Reject text that would break the competition gate."""
    char_count = len(text)
    word_count = len(text.split())
    if char_count < 1 or char_count > MAX_CHARS:
        raise ValueError(f"label has {char_count} characters, gate is 1-180")
    if word_count > MAX_WORDS:
        raise ValueError(f"label has {word_count} words, gate is at most 25")


def write_label() -> Path:
    """Validate the label and write it to entry.txt, then return its path."""
    check_gate(LABEL)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_file = target_dir / "entry.txt"
    entry_file.write_text(LABEL + "\n", encoding="utf-8")
    return entry_file


def main() -> None:
    entry_file = write_label()
    print(f"Wrote warning label to {entry_file}")


if __name__ == "__main__":
    main()
