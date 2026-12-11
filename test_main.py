# SPDX-License-Identifier: MIT
"""Offered checks: bounds, banned sponsor cliches, single-sentence shape."""

import unittest

from main import MESSAGE

FORBIDDEN = (
    "session expired",
    "standup",
    "did you run the tests",
    "run the tests",
    "deploy",
    "sorry",
    "apolog",
)


def verify() -> None:
    assert 1 <= len(MESSAGE) <= 160
    assert len(MESSAGE) == 129
    assert MESSAGE.strip() == MESSAGE
    assert "\n" not in MESSAGE
    assert "\r" not in MESSAGE
    MESSAGE.encode("utf-8").decode("utf-8")
    lowered = MESSAGE.lower()
    for bad in FORBIDDEN:
        assert bad not in lowered
    assert MESSAGE.startswith("refactor: at 3 a.m., unasked,")
    assert "the cleanup before the backup" in MESSAGE
    assert MESSAGE.endswith("archiving nothing.")
    assert MESSAGE.count(".") == 3
    assert len(MESSAGE.encode("utf-8")) == 129
    assert "monolith" not in lowered and "twelve" not in lowered
    assert "resilience" not in lowered and "outage" not in lowered


class MessageChecks(unittest.TestCase):
    def test_all(self):
        verify()


if __name__ == "__main__":
    verify()
    print("survivor verified:", len(MESSAGE))
