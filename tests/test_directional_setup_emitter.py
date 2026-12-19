"""Regression contracts for the shared bullish/bearish setup emitter.

These tests verify that the two directional call sites use one implementation
and that the implementation retains the original direction-specific geometry.
PineTS runtime CI complements these source-level contracts.
"""
from pathlib import Path
import re
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"


class DirectionalSetupEmitterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = SOURCE.read_text(encoding="utf-8")
        start = cls.source.index("f_emit_double_leg_setup(")
        end = cls.source.index("\nf_process_double_leg(", start)
        cls.helper = cls.source[start:end]
        cls.double_leg = cls.source[end:]

    def test_one_shared_emitter_replaces_mirrored_creation_branches(self):
        self.assertEqual(
            len(re.findall(r"^f_emit_double_leg_setup\(", self.source, re.MULTILINE)),
            1,
        )
        self.assertEqual(
            len(re.findall(r"f_emit_double_leg_setup\(1,", self.double_leg)),
            1,
        )
        self.assertEqual(
            len(re.findall(r"f_emit_double_leg_setup\(-1,", self.double_leg)),
            1,
        )
        self.assertNotIn("if bullSetupQualified and", self.double_leg)
        self.assertNotIn("if bearSetupQualified and", self.double_leg)

    def test_emitter_keeps_directional_invalidation_boundaries(self):
        self.assertIn(
            "bullish ? (blockBreakRule == \"Wick\" ? low[obOffset] < chosenObBottom : close[obOffset] < chosenObBottom)",
            self.helper,
        )
        self.assertIn(
            "(blockBreakRule == \"Wick\" ? high[obOffset] > chosenObTop : close[obOffset] > chosenObTop)",
            self.helper,
        )

    def test_emitter_keeps_directional_retracement_geometry(self):
        self.assertIn("bullish ? v1 - v0 : v0 - v1", self.helper)
        self.assertIn(
            "bullish ? (v1 - v2) / firstLegRange : (v2 - v1) / firstLegRange",
            self.helper,
        )
        self.assertIn(
            "bullish ? v1 - firstLegRange * retracementRatio : v1 + firstLegRange * retracementRatio",
            self.helper,
        )

    def test_entry_ob_storage_and_retention_are_single_sourced(self):
        self.assertEqual(len(re.findall(r"box\.new\(", self.helper)), 1)
        self.assertEqual(len(re.findall(r"array\.push\(firstLegEntryOb", self.helper)), 17)
        self.assertEqual(len(re.findall(r"box\.delete\(array\.shift\(firstLegEntryObBoxes\)\)", self.helper)), 1)
        self.assertIn("array.push(firstLegEntryObDirections, direction)", self.helper)

    def test_fvg_and_projection_calls_receive_the_selected_direction(self):
        self.assertEqual(len(re.findall(r"f_associate_ltf_fvgs\(", self.helper)), 3)
        self.assertEqual(len(re.findall(r"f_scan_first_leg\(", self.helper)), 2)
        self.assertIn("ltf1ProjectionTimeframe, direction,", self.helper)
        self.assertIn("f_scan_first_leg(b2, b3, direction,", self.helper)

    def test_parent_setup_state_is_returned_and_chained_between_directions(self):
        self.assertIn("outNextParentSetupId += 1", self.helper)
        self.assertIn("outNextEntryObId += 1", self.helper)
        self.assertIn("doubleLegOut_nextParentSetupId := bullEmit_nextParentSetupId", self.double_leg)
        self.assertIn("doubleLegOut_nextParentSetupId", self.double_leg[self.double_leg.index("f_emit_double_leg_setup(-1,"):])

    def test_ltf_event_matching_uses_shared_directional_scans(self):
        self.assertEqual(len(re.findall(r"^f_has_sequence_in_ranges\(", self.source, re.MULTILINE)), 1)
        self.assertEqual(len(re.findall(r"^f_has_sequence_in_range\(", self.source, re.MULTILINE)), 1)
        self.assertEqual(len(re.findall(r"^f_latest_sequence_within_age\(", self.source, re.MULTILINE)), 1)
        self.assertIn("direction == 1 ? scannerState.fBullBosSequences : scannerState.fBearBosSequences", self.source)
        self.assertIn("direction == 1 ? scannerState.fBullMomentumSequences : scannerState.fBearMomentumSequences", self.source)
        self.assertIn("direction == 1 ? scannerState.fBullSweepSequences : scannerState.fBearSweepSequences", self.source)
        self.assertNotIn("bool lowerBullBosInLeg = false", self.source)
        self.assertNotIn("bool lowerBearBosInLeg = false", self.source)
        self.assertNotIn("matchedBullSweepSequence", self.source)
        self.assertNotIn("matchedBearSweepSequence", self.source)
        self.assertEqual(self.source.count("bool ltfBullReady ="), 1)
        self.assertEqual(self.source.count("bool ltfBearReady ="), 1)

if __name__ == "__main__":
    unittest.main()
