# SPDX-License-Identifier: MIT
"""Re-check the entry sentence before anyone trusts the output file."""

import unittest

from main import GRADED_SENTENCE

SPONSOR_CLICHES = (
    "session expired",
    "standup",
    "did you run the tests",
    "run the tests",
    "deploy",
    "sorry",
    "apolog",
)


def verify_sentence() -> None:
    # Competition gate: UTF-8 text between 1 and 160 characters, one line.
    assert 1 <= len(GRADED_SENTENCE) <= 160
    assert len(GRADED_SENTENCE) == 112
    assert len(GRADED_SENTENCE.encode("utf-8")) == 112
    assert GRADED_SENTENCE.strip() == GRADED_SENTENCE
    assert "\n" not in GRADED_SENTENCE and "\r" not in GRADED_SENTENCE
    GRADED_SENTENCE.encode("utf-8").decode("utf-8")
    lowered = GRADED_SENTENCE.lower()
    for cliche in SPONSOR_CLICHES:
        assert cliche not in lowered, cliche
    assert GRADED_SENTENCE.startswith("refactor: at 3 a.m., unasked,")
    # Stated intent must stay in the graded text itself.
    assert "for tidy handovers" in GRADED_SENTENCE
    # Pivot is the closing gratitude clause, not a final storage object.
    assert GRADED_SENTENCE.endswith("reviews now thank me first.")
    assert GRADED_SENTENCE.count(".") == 3
    assert GRADED_SENTENCE.count("a.m.") == 1
    # Retired mechanisms stay retired: no incumbent skeleton returns.
    for stale in (
        "monolith",
        "twelve",
        "resilience",
        "outage",
        "cleanup before the backup",
        "archiving nothing",
        "cache purge",
        "stale entries",
        "taught the check",
        "the bug wrote",
        "vector",
        "services",
        "billing",
        "receipts",
    ):
        assert stale not in lowered, stale


class SentenceGateTests(unittest.TestCase):
    def test_sentence_gate(self):
        verify_sentence()


if __name__ == "__main__":
    verify_sentence()
    print("entry gate ok:", len(GRADED_SENTENCE))
