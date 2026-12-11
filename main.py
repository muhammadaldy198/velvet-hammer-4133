# SPDX-License-Identifier: MIT
"""Emit the judged one-liner into the grader's output file."""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")

MESSAGE = (
    "refactor: at 3 a.m., unasked, I deleted the nightly cache purge; "
    "stale entries now renew themselves just by being read."
)


def run() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    run()
