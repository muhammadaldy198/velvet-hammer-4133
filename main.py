# SPDX-License-Identifier: MIT
"""Write the single judging sentence to the sandbox output path."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The whole deliverable is this one sentence. The grader reads only the file
# this program writes, so the text below is the entry itself.
ENTRY_TEXT = "refactor: at 3 a.m., unasked, I ran the cleanup before the backup; backups now complete perfectly every night, archiving nothing."


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
