"""Reference tests for direction-generic LTF entry FVG array maintenance."""
from __future__ import annotations

from pathlib import Path
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"


def evict_stale_candidates(
    sequences: list[int], tops: list[float], bottoms: list[float], threshold: int,
) -> tuple[list[int], list[float], list[float]]:
    stale_count = 0
    while stale_count < len(sequences) and sequences[stale_count] < threshold:
        stale_count += 1
    return sequences[stale_count:], tops[stale_count:], bottoms[stale_count:]


def retire_entry_candidates(
    direction: int,
    current_sequence: int,
    current_low: float,
    current_high: float,
    sequences: list[int],
    tops: list[float],
    bottoms: list[float],
) -> tuple[list[int], list[float], list[float]]:
    kept = list(zip(sequences, tops, bottoms))
    for index in range(len(kept) - 1, -1, -1):
        sequence, top, bottom = kept[index]
        boundary = top if direction == 1 else bottom
        touched = current_sequence > sequence and (
            current_low <= boundary if direction == 1 else current_high >= boundary
        )
        if touched:
            kept.pop(index)
    return (
        [row[0] for row in kept],
        [row[1] for row in kept],
        [row[2] for row in kept],
    )


class LtfEntryFvgArrayHelperTests(unittest.TestCase):
    def test_pine_uses_shared_helpers_for_both_directional_stores(self):
        source = SOURCE.read_text(encoding="utf-8")
        self.assertEqual(source.count("f_evict_stale_fvg_candidates("), 3)
        self.assertEqual(source.count("f_retire_entry_fvg_candidates("), 3)
        for direction, field in (
            (1, "fBullFvgSequences"),
            (-1, "fBearFvgSequences"),
        ):
            self.assertIn(
                f"f_retire_entry_fvg_candidates({direction}, scannerState.fSequence",
                source,
            )
            self.assertIn(f"scannerState.{field}", source)
        helper = source.split("f_retire_entry_fvg_candidates(", 1)[1].split(
            "\nf_process_entry_scanner(", 1
        )[0]
        self.assertIn("currentSequence > candidateSequence", helper)
        self.assertIn("array.remove(sequences, candidateIndex)", helper)
        self.assertIn("array.remove(tops, candidateIndex)", helper)
        self.assertIn("array.remove(bottoms, candidateIndex)", helper)

    def test_stale_eviction_removes_only_oldest_prefix_and_keeps_arrays_aligned(self):
        result = evict_stale_candidates(
            [2, 4, 6, 8], [12.0, 14.0, 16.0, 18.0],
            [10.0, 11.0, 13.0, 15.0], 6,
        )
        self.assertEqual(result, ([6, 8], [16.0, 18.0], [13.0, 15.0]))

    def test_stale_eviction_keeps_candidates_equal_to_threshold(self):
        result = evict_stale_candidates(
            [4, 5, 6], [14.0, 15.0, 16.0], [10.0, 11.0, 12.0], 5,
        )
        self.assertEqual(result, ([5, 6], [15.0, 16.0], [11.0, 12.0]))

    def test_bullish_candidate_retires_on_upper_boundary_only_after_its_own_bar(self):
        result = retire_entry_candidates(
            1, 5, 104.0, 109.0,
            [4, 5], [105.0, 108.0], [100.0, 103.0],
        )
        self.assertEqual(result, ([5], [108.0], [103.0]))

    def test_bearish_candidate_retires_on_lower_boundary_only_after_its_own_bar(self):
        result = retire_entry_candidates(
            -1, 5, 91.0, 96.0,
            [4, 5], [100.0, 98.0], [95.0, 92.0],
        )
        self.assertEqual(result, ([5], [98.0], [92.0]))

    def test_multiple_touched_candidates_are_removed_newest_first_without_index_drift(self):
        result = retire_entry_candidates(
            1, 10, 90.0, 110.0,
            [2, 4, 6], [105.0, 108.0, 112.0], [100.0, 103.0, 106.0],
        )
        self.assertEqual(result, ([], [], []))


if __name__ == "__main__":
    unittest.main()
