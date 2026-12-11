# SPDX-License-Identifier: MIT
"""Emit the chosen one-line commit message for the grader sandbox."""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")
MESSAGE = "refactor: at 3 a.m., unasked, I split the monolith into twelve services for resilience; the next outage arrives all at once, twelve ways."


def run() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    run()
