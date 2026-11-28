"""Reference-contract tests for independent LTF FVG projection slots.

These tests validate explicitly documented projection rules, not Pine execution.
"""
from __future__ import annotations

import unittest
from dataclasses import dataclass


def is_strictly_lower(selected_seconds: int, host_seconds: int) -> bool:
    return selected_seconds > 0 and host_seconds > 0 and selected_seconds < host_seconds


def detect_three_candle_fvg(
    high_two_bars_ago: float,
    low_two_bars_ago: float,
    current_high: float,
    current_low: float,
) -> int:
    """Return +1 bullish, -1 bearish, or 0; boundaries are strict."""
    if current_low > high_two_bars_ago:
        return 1
    if low_two_bars_ago > current_high:
        return -1
    return 0


@dataclass(frozen=True)
class ProjectionIdentity:
    slot: int
    timeframe: str
    source_confirmation_time: int
    parent_setup_id: int


def duplicate_key(item: ProjectionIdentity) -> tuple[int, int, int]:
    return item.slot, item.source_confirmation_time, item.parent_setup_id


class LtfProjectionContractTests(unittest.TestCase):
    def test_equal_or_higher_timeframes_are_invalid(self):
        self.assertFalse(is_strictly_lower(300, 300))
        self.assertFalse(is_strictly_lower(900, 300))
        self.assertFalse(is_strictly_lower(0, 300))

    def test_lower_timeframe_is_valid(self):
        self.assertTrue(is_strictly_lower(60, 300))

    def test_same_timeframe_in_two_slots_remains_two_records(self):
        first = ProjectionIdentity(1, "1", 1_000, 50)
        second = ProjectionIdentity(2, "1", 1_000, 50)
        self.assertNotEqual(duplicate_key(first), duplicate_key(second))

    def test_same_slot_source_and_parent_is_duplicate(self):
        first = ProjectionIdentity(1, "1", 1_000, 50)
        duplicate = ProjectionIdentity(1, "1", 1_000, 50)
        self.assertEqual(duplicate_key(first), duplicate_key(duplicate))

    def test_different_parent_setup_preserves_distinct_lineage(self):
        first = ProjectionIdentity(1, "1", 1_000, 50)
        second = ProjectionIdentity(1, "1", 1_000, 51)
        self.assertNotEqual(duplicate_key(first), duplicate_key(second))

    def test_bullish_fvg_uses_strict_gap_inequality(self):
        self.assertEqual(detect_three_candle_fvg(100, 90, 115, 101), 1)
        self.assertEqual(detect_three_candle_fvg(100, 90, 115, 100), 0)

    def test_bearish_fvg_uses_strict_gap_inequality(self):
        self.assertEqual(detect_three_candle_fvg(110, 101, 100, 90), -1)
        self.assertEqual(detect_three_candle_fvg(110, 100, 100, 90), 0)

    def test_overlapping_ranges_do_not_form_fvg(self):
        self.assertEqual(detect_three_candle_fvg(100, 90, 105, 95), 0)


if __name__ == "__main__":
    unittest.main()
