# SPDX-License-Identifier: MIT
"""Checks for the survivor line written by main.py (script and unittest)."""

import unittest

from main import TEXT

BANNED = [
    "session expired",
    "standup",
    "did you run the tests",
    "run the tests",
    "deploy",
    "sorry",
    "apolog",
]


def check() -> None:
    assert 1 <= len(TEXT) <= 160, f"char count {len(TEXT)} out of gate 1-160"
    assert len(TEXT) == 137, f"survivor char count drifted: {len(TEXT)}"
    assert "\n" not in TEXT and "\r" not in TEXT, "must be one line"
    assert TEXT.strip(), "must not be only whitespace"
    TEXT.encode("utf-8").decode("utf-8")  # UTF-8 round-trip
    low = TEXT.lower()
    for phrase in BANNED:
        assert phrase not in low, f"banned phrase present: {phrase}"
    assert TEXT.startswith("refactor: at 3 a.m., unasked,"), "3 a.m. + unasked must open the line"
    assert "for resilience" in TEXT, "noble goal must be stated (C4 overconfidence)"
    assert "the next outage arrives" in TEXT, "concrete consequence must be named"
    assert TEXT.endswith("twelve ways."), "concrete pivot must land last"
    assert TEXT.count(".") == 3, "one sentence: 2 dots in '3 a.m.' + final period only"
    assert len(TEXT.encode("utf-8")) == 137, "byte count must match char count (ASCII)"


class TestSurvivor(unittest.TestCase):
    def test_gate_and_content(self):
        check()


if __name__ == "__main__":
    check()
    print(f"OK survivor {len(TEXT)} chars: {TEXT}")
