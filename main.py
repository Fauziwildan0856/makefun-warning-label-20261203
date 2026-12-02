"""The Most Honest Warning Label for Humans.

Writes a single plain-text warning label for the box of a human being
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``output``).

The label is one sentence, 116 characters and 16 words, inside the
competition gate (1-180 characters, at most 25 words, plain text):

    WARNING: This human reads the instructions, skips the instructions,
    then blames the instructions when nothing works.

Only the Python standard library is used.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "WARNING: This human reads the instructions, skips the instructions, "
    "then blames the instructions when nothing works."
)


def main() -> None:
    """Write the warning label to entry.txt in the output directory."""
    # Guard the competition gate before writing: 1-180 characters,
    # at most 25 words, one plain sentence.
    if not 1 <= len(ENTRY_TEXT) <= 180 or len(ENTRY_TEXT.split()) > 25:
        raise ValueError("entry text breaks the competition gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
