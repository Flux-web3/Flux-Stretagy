"""Reference tests for freshness of LTF FVG entry-boundary candidates.

The independent model tests the intended source-time lifecycle. The Pine source
order guard checks that candidates are pruned before new FVGs are appended and
before the four-pivot setup selects an entry reference. These tests do not run
or compile Pine Script.
"""
from __future__ import annotations

import unittest
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class FvgEntryCandidate:
    sequence: int
    direction: int  # +1 bullish FVG, -1 bearish FVG
    entry_boundary: float


def retire_touched_candidates(
    candidates: list[FvgEntryCandidate],
    current_sequence: int,
    current_high: float,
    current_low: float,
) -> list[FvgEntryCandidate]:
    """Keep only candidates whose entry-side boundary has not been revisited."""
    retained: list[FvgEntryCandidate] = []
    for candidate in candidates:
        later_source_bar = current_sequence > candidate.sequence
        touched = (
            candidate.direction == 1 and current_low <= candidate.entry_boundary
        ) or (
            candidate.direction == -1 and current_high >= candidate.entry_boundary
        )
        if not (later_source_bar and touched):
            retained.append(candidate)
    return retained


class LtfFvgEntryFreshnessTests(unittest.TestCase):
    def test_bullish_boundary_remains_available_until_a_later_low_touches_it(self):
        candidate = FvgEntryCandidate(10, 1, 1.1050)
        retained = retire_touched_candidates([candidate], 11, 1.1100, 1.1060)
        self.assertEqual(retained, [candidate])

    def test_bullish_boundary_is_retired_on_exact_later_touch(self):
        candidate = FvgEntryCandidate(10, 1, 1.1050)
        retained = retire_touched_candidates([candidate], 11, 1.1100, 1.1050)
        self.assertEqual(retained, [])

    def test_bearish_boundary_remains_available_until_a_later_high_touches_it(self):
        candidate = FvgEntryCandidate(10, -1, 1.1050)
        retained = retire_touched_candidates([candidate], 11, 1.1040, 1.1000)
        self.assertEqual(retained, [candidate])

    def test_bearish_boundary_is_retired_on_exact_later_touch(self):
        candidate = FvgEntryCandidate(10, -1, 1.1050)
        retained = retire_touched_candidates([candidate], 11, 1.1050, 1.1000)
        self.assertEqual(retained, [])

    def test_creation_candle_cannot_consume_its_own_fvg_candidate(self):
        candidate = FvgEntryCandidate(10, 1, 1.1050)
        retained = retire_touched_candidates([candidate], 10, 1.1100, 1.1040)
        self.assertEqual(retained, [candidate])

    def test_touched_latest_candidate_is_removed_but_older_untouched_candidate_survives(self):
        older = FvgEntryCandidate(8, 1, 1.1000)
        newer = FvgEntryCandidate(10, 1, 1.1050)
        retained = retire_touched_candidates([older, newer], 11, 1.1100, 1.1040)
        self.assertEqual(retained, [older])

    def test_bullish_pruning_does_not_remove_bearish_candidates(self):
        bullish = FvgEntryCandidate(10, 1, 1.1050)
        bearish = FvgEntryCandidate(10, -1, 1.1100)
        retained = retire_touched_candidates([bullish, bearish], 11, 1.1050, 1.1000)
        self.assertEqual(retained, [bearish])

    def test_shared_pine_scanner_removes_all_parallel_fvg_fields_together(self):
        source_path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        source = source_path.read_text(encoding="utf-8")
        scanner_start = source.index("f_process_entry_scanner(LtfEntryScanner scannerState")
        scanner_end = source.index("string htfBias1RequestTimeframe", scanner_start)
        scanner = source[scanner_start:scanner_end]

        stale_pruning = scanner.index("f_evict_stale_fvg_candidates(")
        boundary_retirement = scanner.index("// Retire entry-side FVG candidates at their direction-specific boundary")
        new_fvg_detection = scanner.index("// First-leg LTF momentum can be a directional FVG or displacement")
        pattern_selection = scanner.index("if ltfBullReady or ltfBearReady")
        self.assertLess(stale_pruning, boundary_retirement)
        self.assertLess(boundary_retirement, new_fvg_detection)
        self.assertLess(new_fvg_detection, pattern_selection)

        self.assertIn(
            "f_retire_entry_fvg_candidates(1, scannerState.fSequence, intrabarLow, intrabarHigh, scannerState.fBullFvgSequences, scannerState.fBullFvgTops, scannerState.fBullFvgBottoms)",
            scanner,
        )
        self.assertIn(
            "f_retire_entry_fvg_candidates(-1, scannerState.fSequence, intrabarLow, intrabarHigh, scannerState.fBearFvgSequences, scannerState.fBearFvgTops, scannerState.fBearFvgBottoms)",
            scanner,
        )
        helper = source.split("f_retire_entry_fvg_candidates(", 1)[1].split(
            "\nf_process_entry_scanner(", 1
        )[0]
        self.assertIn("currentSequence > candidateSequence", helper)
        self.assertIn("currentLow <= candidateEntryBoundary", helper)
        self.assertIn("currentHigh >= candidateEntryBoundary", helper)
        for field in ("sequences", "tops", "bottoms"):
            self.assertIn(f"array.remove({field}, candidateIndex)", helper)
        self.assertIn("float selectedEntryPrice = fvgBoundaryRiskAcceptable ? fvgBoundaryEntry : parentObRiskAcceptable ? parentObBoundaryEntry : na", scanner)
        self.assertIn("stopDistanceFromFvg > 0", scanner)
        self.assertIn("stopDistanceFromOb > 0", scanner)



if __name__ == "__main__":
    unittest.main()
