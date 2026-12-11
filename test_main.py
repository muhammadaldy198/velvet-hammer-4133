# SPDX-License-Identifier: MIT
"""Local gate checks for the one-sentence entry."""

import unittest

from main import ENTRY_TEXT

BANNED_PHRASES = (
    "session expired",
    "standup",
    "did you run the tests",
    "run the tests",
    "deploy",
    "sorry",
    "apolog",
)


def check_entry() -> None:
    # RULES gate: UTF-8 text, 1 to 160 characters, not only whitespace.
    assert 1 <= len(ENTRY_TEXT) <= 160
    assert len(ENTRY_TEXT) == 129
    assert len(ENTRY_TEXT.encode("utf-8")) == 129
    assert ENTRY_TEXT.strip() == ENTRY_TEXT
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT
    ENTRY_TEXT.encode("utf-8").decode("utf-8")
    lowered = ENTRY_TEXT.lower()
    for phrase in BANNED_PHRASES:
        assert phrase not in lowered, phrase
    assert ENTRY_TEXT.startswith("refactor: at 3 a.m., unasked,")
    assert "the cleanup before the backup" in ENTRY_TEXT
    assert ENTRY_TEXT.endswith("archiving nothing.")
    assert ENTRY_TEXT.count(".") == 3
    # Skeletons of the retired survivor must not come back.
    for stale in ("monolith", "twelve", "resilience", "outage"):
        assert stale not in lowered, stale


class EntryGateTests(unittest.TestCase):
    def test_gate(self):
        check_entry()


if __name__ == "__main__":
    check_entry()
    print("entry gate ok:", len(ENTRY_TEXT))
