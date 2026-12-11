# SPDX-License-Identifier: MIT
"""Local gate checks for the one-sentence entry."""

import unittest

from main import MESSAGE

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
    assert 1 <= len(MESSAGE) <= 160
    assert len(MESSAGE) == 119
    assert len(MESSAGE.encode("utf-8")) == 119
    assert MESSAGE.strip() == MESSAGE
    assert "\n" not in MESSAGE and "\r" not in MESSAGE
    MESSAGE.encode("utf-8").decode("utf-8")
    lowered = MESSAGE.lower()
    for phrase in BANNED_PHRASES:
        assert phrase not in lowered, phrase
    assert MESSAGE.startswith("refactor: at 3 a.m., unasked,")
    assert "the nightly cache purge" in MESSAGE
    assert MESSAGE.endswith("just by being read.")
    assert MESSAGE.count(".") == 2
    assert MESSAGE.count(".") + MESSAGE.count("a.m.") == 4
    # Skeletons of the retired survivors must not come back.
    for stale in ("monolith", "twelve", "resilience", "outage", "cleanup before the backup", "archiving nothing"):
        assert stale not in lowered, stale


class EntryGateTests(unittest.TestCase):
    def test_gate(self):
        check_entry()


if __name__ == "__main__":
    check_entry()
    print("entry gate ok:", len(MESSAGE))
