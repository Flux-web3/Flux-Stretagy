"""Deterministic OHLC stream tests for the LTF FVG projection lifecycle.

The fixture runner is an independent reference model. It processes source bars
chronologically and does not execute or claim equivalence with Pine.
"""
from __future__ import annotations

import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Bar:
    open_time: int
    close_time: int
    high: float
    low: float

    def __post_init__(self) -> None:
        if self.close_time <= self.open_time:
            raise ValueError("bar close_time must be after open_time")
        if self.high < self.low:
            raise ValueError("bar high must be greater than or equal to low")


@dataclass(frozen=True)
class FvgCandidate:
    direction: int
    top: float
    bottom: float
    midpoint: float
    first_time: int
    confirmed_time: int


def detect_candidates(bars: list[Bar]) -> list[FvgCandidate]:
    """Detect confirmed three-candle FVGs from a chronological OHLC stream."""
    for previous, current in zip(bars, bars[1:]):
        if current.open_time < previous.close_time:
            raise ValueError("source bars must be chronological and non-overlapping")

    candidates: list[FvgCandidate] = []
    for index in range(2, len(bars)):
        first = bars[index - 2]
        third = bars[index]

        # Strict inequalities are intentional: touching boundaries are not gaps.
        if third.low > first.high:
            top, bottom = third.low, first.high
            candidates.append(FvgCandidate(
                direction=1,
                top=top,
                bottom=bottom,
                midpoint=(top + bottom) / 2,
                first_time=first.open_time,
                confirmed_time=third.close_time,
            ))
        elif first.low > third.high:
            top, bottom = first.low, third.high
            candidates.append(FvgCandidate(
                direction=-1,
                top=top,
                bottom=bottom,
                midpoint=(top + bottom) / 2,
                first_time=first.open_time,
                confirmed_time=third.close_time,
            ))
    return candidates


def mitigated_before_parent_confirmation(
    candidate: FvgCandidate,
    bars: list[Bar],
    parent_confirmation_time: int,
) -> bool:
    """Use only later source bars confirmed no later than parent confirmation."""
    for bar in bars:
        if bar.open_time < candidate.confirmed_time:
            continue
        if bar.close_time > parent_confirmation_time:
            continue
        if candidate.direction == 1 and bar.low <= candidate.midpoint:
            return True
        if candidate.direction == -1 and bar.high >= candidate.midpoint:
            return True
    return False


def contained_in_leg(candidate: FvgCandidate, leg_start: int, leg_end: int) -> bool:
    return (
        candidate.first_time >= leg_start
        and candidate.confirmed_time <= leg_end
        and candidate.first_time <= candidate.confirmed_time
    )


class LtfHistoricalStreamTests(unittest.TestCase):
    def bullish_fixture(self) -> list[Bar]:
        return [
            Bar(0, 10, 100, 90),
            Bar(10, 20, 110, 101),
            Bar(20, 30, 115, 105),
        ]

    def bearish_fixture(self) -> list[Bar]:
        return [
            Bar(0, 10, 110, 100),
            Bar(10, 20, 99, 90),
            Bar(20, 30, 95, 85),
        ]

    def test_bullish_candidate_is_created_after_third_bar_closes(self):
        candidates = detect_candidates(self.bullish_fixture())
        self.assertEqual(len(candidates), 1)
        self.assertEqual(
            (candidates[0].direction, candidates[0].top, candidates[0].bottom,
             candidates[0].midpoint, candidates[0].first_time,
             candidates[0].confirmed_time),
            (1, 105, 100, 102.5, 0, 30),
        )

    def test_bearish_candidate_is_created_after_third_bar_closes(self):
        candidates = detect_candidates(self.bearish_fixture())
        self.assertEqual(len(candidates), 1)
        self.assertEqual(
            (candidates[0].direction, candidates[0].top, candidates[0].bottom,
             candidates[0].midpoint, candidates[0].confirmed_time),
            (-1, 100, 95, 97.5, 30),
        )

    def test_touching_first_candle_boundary_does_not_create_fvg(self):
        bars = [
            Bar(0, 10, 100, 90),
            Bar(10, 20, 110, 101),
            Bar(20, 30, 115, 100),
        ]
        self.assertEqual(detect_candidates(bars), [])

    def test_overlapping_ranges_do_not_create_fvg(self):
        bars = [
            Bar(0, 10, 100, 90),
            Bar(10, 20, 105, 95),
            Bar(20, 30, 103, 92),
        ]
        self.assertEqual(detect_candidates(bars), [])

    def test_midpoint_touch_on_first_later_source_bar_mitigates(self):
        candidate = detect_candidates(self.bullish_fixture())[0]
        bars = self.bullish_fixture() + [Bar(30, 40, 108, 102.5)]
        self.assertTrue(mitigated_before_parent_confirmation(candidate, bars, 40))

    def test_third_gap_bar_is_not_reused_as_post_confirmation_mitigation(self):
        candidate = detect_candidates(self.bullish_fixture())[0]
        # The candidate's third candle is confirmed at 30. Its own low is
        # above the midpoint; only a subsequent source candle may mitigate it.
        self.assertFalse(
            mitigated_before_parent_confirmation(candidate, self.bullish_fixture(), 30)
        )

    def test_bar_closing_after_parent_confirmation_is_not_pre_mitigation(self):
        candidate = detect_candidates(self.bullish_fixture())[0]
        bars = self.bullish_fixture() + [Bar(30, 40, 108, 100)]
        self.assertFalse(mitigated_before_parent_confirmation(candidate, bars, 35))

    def test_bearish_midpoint_mitigation_uses_high(self):
        candidate = detect_candidates(self.bearish_fixture())[0]
        bars = self.bearish_fixture() + [Bar(30, 40, 97.5, 88)]
        self.assertTrue(mitigated_before_parent_confirmation(candidate, bars, 40))

    def test_parent_leg_requires_full_source_interval_containment(self):
        candidate = detect_candidates(self.bullish_fixture())[0]
        self.assertTrue(contained_in_leg(candidate, 0, 30))
        self.assertFalse(contained_in_leg(candidate, 1, 30))
        self.assertFalse(contained_in_leg(candidate, 0, 29))

    def test_data_gaps_do_not_change_source_timestamp_order(self):
        bars = [
            Bar(0, 10, 100, 90),
            Bar(20, 30, 110, 101),
            Bar(40, 50, 115, 105),
        ]
        candidate = detect_candidates(bars)[0]
        self.assertEqual((candidate.first_time, candidate.confirmed_time), (0, 50))

    def test_non_chronological_or_overlapping_source_bars_are_rejected(self):
        with self.assertRaises(ValueError):
            detect_candidates([
                Bar(0, 10, 100, 90),
                Bar(9, 20, 110, 101),
                Bar(20, 30, 115, 105),
            ])


if __name__ == "__main__":
    unittest.main()
