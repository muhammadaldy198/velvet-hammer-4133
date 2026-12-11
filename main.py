# SPDX-License-Identifier: MIT
"""Write the survivor commit-message line to /output/entry.txt."""

import os

TEXT = (
    "refactor: at 3 a.m., unasked, I split the monolith into twelve services "
    "for resilience; the next outage arrives all at once, twelve ways."
)


def main() -> None:
    path = "/output/entry.txt"
    # ponytail: sandbox supplies /output; makedirs keeps local clean-runs working too
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
