"""Reference-contract tests for the higher-timeframe directional regime gate.

These tests describe the agreed methodology independently of Pine. They do not
compile, execute, or prove equivalence with the production indicator.
"""
from __future__ import annotations

import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class HtfEvidence:
    strong_bias: int  # +1 bullish, -1 bearish, 0 neutral/ambiguous
    bullish_sweep: bool = False
    bearish_sweep: bool = False
    bullish_opposing_break: bool = False
    bearish_opposing_break: bool = False
    bullish_momentum: bool = False
    bearish_momentum: bool = False
    bullish_sequence_ordered: bool = False
    bearish_sequence_ordered: bool = False


@dataclass(frozen=True)
class Decision:
    allowed: bool
    classification: str


def classify_setup(direction: int, evidence: HtfEvidence, filter_enabled: bool = True,
                   timeframe_valid: bool = True) -> Decision:
    if direction not in (-1, 1):
        raise ValueError("direction must be +1 bullish or -1 bearish")
    if not filter_enabled:
        return Decision(True, "unfiltered")
    if not timeframe_valid:
        return Decision(False, "invalid-htf-timeframe")
    if evidence.strong_bias == 0:
        return Decision(True, "no-strong-htf-bias")
    if direction == evidence.strong_bias:
        return Decision(True, "htf-aligned-continuation")
    if direction == 1:
        exceptional = (
            evidence.bullish_sweep
            and evidence.bullish_opposing_break
            and evidence.bullish_momentum
            and evidence.bullish_sequence_ordered
        )
    else:
        exceptional = (
            evidence.bearish_sweep
            and evidence.bearish_opposing_break
            and evidence.bearish_momentum
            and evidence.bearish_sequence_ordered
        )
    return Decision(exceptional, "countertrend-scalp-only" if exceptional else "countertrend-rejected")


class HtfRegimeContractTests(unittest.TestCase):
    def test_aligned_bullish_setup_is_continuation(self):
        self.assertEqual(
            classify_setup(1, HtfEvidence(strong_bias=1)).classification,
            "htf-aligned-continuation",
        )

    def test_aligned_bearish_setup_is_continuation(self):
        self.assertEqual(
            classify_setup(-1, HtfEvidence(strong_bias=-1)).classification,
            "htf-aligned-continuation",
        )

    def test_neutral_or_ambiguous_htf_bias_does_not_impose_countertrend_gate(self):
        self.assertTrue(classify_setup(1, HtfEvidence(strong_bias=0)).allowed)
        self.assertTrue(classify_setup(-1, HtfEvidence(strong_bias=0)).allowed)

    def test_bullish_countertrend_requires_all_three_evidence_families(self):
        complete = HtfEvidence(
            strong_bias=-1, bullish_sweep=True, bullish_opposing_break=True,
            bullish_momentum=True, bullish_sequence_ordered=True,
        )
        self.assertEqual(classify_setup(1, complete).classification, "countertrend-scalp-only")
        for field in ("bullish_sweep", "bullish_opposing_break", "bullish_momentum",
                      "bullish_sequence_ordered"):
            values = dict(
                strong_bias=-1, bullish_sweep=True, bullish_opposing_break=True,
                bullish_momentum=True, bullish_sequence_ordered=True,
            )
            values[field] = False
            self.assertFalse(classify_setup(1, HtfEvidence(**values)).allowed)

    def test_bearish_countertrend_requires_all_three_evidence_families(self):
        complete = HtfEvidence(
            strong_bias=1, bearish_sweep=True, bearish_opposing_break=True,
            bearish_momentum=True, bearish_sequence_ordered=True,
        )
        self.assertEqual(classify_setup(-1, complete).classification, "countertrend-scalp-only")
        for field in ("bearish_sweep", "bearish_opposing_break", "bearish_momentum",
                      "bearish_sequence_ordered"):
            values = dict(
                strong_bias=1, bearish_sweep=True, bearish_opposing_break=True,
                bearish_momentum=True, bearish_sequence_ordered=True,
            )
            values[field] = False
            self.assertFalse(classify_setup(-1, HtfEvidence(**values)).allowed)

    def test_countertrend_without_reversal_evidence_is_rejected(self):
        self.assertFalse(classify_setup(1, HtfEvidence(strong_bias=-1)).allowed)
        self.assertFalse(classify_setup(-1, HtfEvidence(strong_bias=1)).allowed)

    def test_reversal_evidence_must_be_in_sweep_break_momentum_order(self):
        evidence = HtfEvidence(
            strong_bias=-1, bullish_sweep=True, bullish_opposing_break=True,
            bullish_momentum=True, bullish_sequence_ordered=False,
        )
        self.assertFalse(classify_setup(1, evidence).allowed)

    def test_invalid_htf_timeframe_fails_closed_when_filter_enabled(self):
        self.assertFalse(
            classify_setup(1, HtfEvidence(strong_bias=0), timeframe_valid=False).allowed
        )

    def test_disabled_filter_preserves_base_setup_classification(self):
        result = classify_setup(1, HtfEvidence(strong_bias=-1), filter_enabled=False)
        self.assertEqual(result, Decision(True, "unfiltered"))

    def test_invalid_direction_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_setup(0, HtfEvidence(strong_bias=0))


if __name__ == "__main__":
    unittest.main()
