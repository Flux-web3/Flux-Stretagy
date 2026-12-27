"""Reference tests for shared directional entry-FVG selection."""
from __future__ import annotations

from pathlib import Path
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"


def find_entry_fvg_candidate(
    first_sequence: int,
    last_sequence: int,
    sequences: list[int],
    entry_boundaries: list[float],
) -> tuple[int | None, float | None]:
    """Return the newest sequence in the inclusive interval; first duplicate wins."""
    selected_sequence: int | None = None
    selected_boundary: float | None = None
    for sequence, boundary in zip(sequences, entry_boundaries):
        if (
            first_sequence <= sequence <= last_sequence
            and (selected_sequence is None or sequence > selected_sequence)
        ):
            selected_sequence = sequence
            selected_boundary = boundary
    return selected_sequence, selected_boundary


class LtfEntryFvgSelectionTests(unittest.TestCase):
    def test_pine_selects_directional_parallel_arrays_before_one_shared_lookup(self):
        source = SOURCE.read_text(encoding="utf-8")
        self.assertEqual(source.count("f_find_entry_fvg_candidate("), 2)
        self.assertIn(
            "array<int> directionalFvgSequences = readyDirection == 1 ? scannerState.fBullFvgSequences : scannerState.fBearFvgSequences",
            source,
        )
        self.assertIn(
            "array<float> directionalFvgEntryBoundaries = readyDirection == 1 ? scannerState.fBullFvgTops : scannerState.fBearFvgBottoms",
            source,
        )
        self.assertIn(
            "f_find_entry_fvg_candidate(p0Sequence, p1Sequence, directionalFvgSequences, directionalFvgEntryBoundaries)",
            source,
        )

    def test_selects_most_recent_sequence_inside_inclusive_leg_interval(self):
        self.assertEqual(
            find_entry_fvg_candidate(10, 20, [8, 10, 14, 20, 21], [8.0, 10.0, 14.0, 20.0, 21.0]),
            (20, 20.0),
        )

    def test_no_eligible_fvg_returns_na_equivalent(self):
        self.assertEqual(
            find_entry_fvg_candidate(10, 20, [1, 7, 21], [1.0, 7.0, 21.0]),
            (None, None),
        )

    def test_first_entry_wins_when_multiple_fvgs_share_latest_sequence(self):
        self.assertEqual(
            find_entry_fvg_candidate(10, 20, [12, 16, 16], [12.0, 16.1, 16.2]),
            (16, 16.1),
        )

    def test_boundary_value_is_read_from_the_selected_parallel_index(self):
        self.assertEqual(
            find_entry_fvg_candidate(3, 9, [4, 6, 8], [101.5, 102.5, 103.5]),
            (8, 103.5),
        )

    def test_direction_specific_boundaries_remain_bullish_top_and_bearish_bottom(self):
        source = SOURCE.read_text(encoding="utf-8")
        self.assertIn("readyDirection == 1 ? scannerState.fBullFvgTops : scannerState.fBearFvgBottoms", source)
        helper = source.split("f_find_entry_fvg_candidate(", 1)[1].split(
            "\nf_process_entry_scanner(", 1
        )[0]
        self.assertIn("array.get(entryBoundaries, candidateIndex)", helper)
        self.assertIn("candidateSequence >= firstSequence", helper)
        self.assertIn("candidateSequence <= lastSequence", helper)
        self.assertIn("candidateSequence > selectedSequence", helper)


if __name__ == "__main__":
    unittest.main()
