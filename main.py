# SPDX-License-Identifier: MIT
"""Emit this entry's single commit sentence for the grading file."""

from pathlib import Path

ENTRY_DESTINATION = Path("/output/entry.txt")

GRADED_SENTENCE = (
    "refactor: at 3 a.m., unasked, I added my key as owner everywhere "
    "for tidy handovers; reviews now thank me first."
)


def main() -> None:
    ENTRY_DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_DESTINATION.write_text(GRADED_SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
