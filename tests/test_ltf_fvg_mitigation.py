"""Reference tests for the Pine LTF FVG candidate-mitigation algorithm.

These tests validate the timestamp lower-bound + suffix-extrema logic against
a simple chronological oracle. They do not compile or execute Pine Script.
Run with: python -m unittest discover -s tests -v
"""
from __future__ import annotations

import random
import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    direction: int  # +1 bullish, -1 bearish
    midpoint: float
    confirmed_time: int  # third source candle's time_close


def naive_mitigated(candidate: Candidate, times: list[int],
                    highs: list[float], lows: list[float]) -> bool:
    """Chronological oracle: only candles opening at/after source confirmation."""
    for timestamp, high, low in zip(times, highs, lows):
        if timestamp < candidate.confirmed_time:
            continue
        if candidate.direction == 1 and low <= candidate.midpoint:
            return True
        if candidate.direction == -1 and high >= candidate.midpoint:
            return True
    return False


def suffix_mitigated(candidate: Candidate, times: list[int],
                     highs: list[float], lows: list[float]) -> bool:
    """Equivalent O(log N) query after O(N) suffix-extrema preprocessing."""
    count = len(times)
    if count == 0:
        return False

    suffix_min_lows = [0.0] * count
    suffix_max_highs = [0.0] * count
    running_min = float("inf")
    running_max = float("-inf")
    for index in range(count - 1, -1, -1):
        running_min = min(running_min, lows[index])
        running_max = max(running_max, highs[index])
        suffix_min_lows[index] = running_min
        suffix_max_highs[index] = running_max

    # lower_bound(times, candidate.confirmed_time)
    left, right = 0, count
    while left < right:
        middle = (left + right) // 2
        if times[middle] < candidate.confirmed_time:
            left = middle + 1
        else:
            right = middle

    if left == count:
        return False
    if candidate.direction == 1:
        return suffix_min_lows[left] <= candidate.midpoint
    return suffix_max_highs[left] >= candidate.midpoint


class LtfFvgMitigationEquivalenceTests(unittest.TestCase):
    def test_bullish_touch_at_midpoint_is_inclusive(self):
        candidate = Candidate(1, 100.0, 30)
        self.assertTrue(suffix_mitigated(candidate, [10, 20, 30, 40],
                                          [120, 121, 119, 118],
                                          [110, 109, 105, 100]))

    def test_bearish_touch_at_midpoint_is_inclusive(self):
        candidate = Candidate(-1, 100.0, 30)
        self.assertTrue(suffix_mitigated(candidate, [10, 20, 30, 40],
                                          [90, 91, 95, 100],
                                          [80, 81, 82, 83]))

    def test_third_candle_is_not_used_before_its_close(self):
        candidate = Candidate(1, 100.0, 31)
        # The third candle opens at 30 and has a low below midpoint, but closes
        # at 31. The next candle opens at 31 and is the first eligible candle.
        self.assertFalse(suffix_mitigated(candidate, [10, 20, 30],
                                           [110, 111, 112],
                                           [105, 104, 90]))
        self.assertTrue(suffix_mitigated(candidate, [10, 20, 30, 31],
                                          [110, 111, 112, 113],
                                          [105, 104, 90, 100]))

    def test_candidate_confirmed_after_batch_is_not_mitigated(self):
        candidate = Candidate(-1, 100.0, 50)
        self.assertFalse(suffix_mitigated(candidate, [10, 20, 30, 40],
                                           [110, 120, 130, 140],
                                           [90, 91, 92, 93]))

    def test_no_later_candle_means_no_mitigation(self):
        candidate = Candidate(1, 100.0, 30)
        self.assertFalse(suffix_mitigated(candidate, [10, 20, 30],
                                           [120, 121, 122],
                                           [110, 109, 90]))

    def test_randomized_equivalence_against_naive_oracle(self):
        rng = random.Random(20261128)
        for _ in range(10_000):
            count = rng.randint(1, 80)
            times = sorted(rng.sample(range(1, 10_000), count))
            lows = [rng.uniform(1, 500) for _ in range(count)]
            highs = [low + rng.uniform(0, 30) for low in lows]
            for _ in range(20):
                candidate = Candidate(
                    direction=rng.choice((1, -1)),
                    midpoint=rng.uniform(1, 530),
                    confirmed_time=rng.randint(0, 10_001),
                )
                self.assertEqual(
                    naive_mitigated(candidate, times, highs, lows),
                    suffix_mitigated(candidate, times, highs, lows),
                )


if __name__ == "__main__":
    unittest.main()
