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
    assert len(MESSAGE) == 137
    assert MESSAGE.strip() == MESSAGE
    assert "\n" not in MESSAGE
    assert "\r" not in MESSAGE
    MESSAGE.encode("utf-8").decode("utf-8")
    lowered = MESSAGE.lower()
    for bad in FORBIDDEN:
        assert bad not in lowered
    assert MESSAGE.startswith("refactor: at 3 a.m., unasked,")
    assert "for resilience" in MESSAGE
    assert "the next outage arrives" in MESSAGE
    assert MESSAGE.endswith("twelve ways.")
    assert MESSAGE.count(".") == 3
    assert len(MESSAGE.encode("utf-8")) == 137


class MessageChecks(unittest.TestCase):
    def test_all(self):
        verify()


if __name__ == "__main__":
    verify()
    print("survivor verified:", len(MESSAGE))
