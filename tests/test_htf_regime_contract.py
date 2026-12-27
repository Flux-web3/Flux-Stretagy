"""Reference-contract tests for the higher-timeframe directional regime gate.

These tests describe the agreed methodology independently of Pine. They do not
compile, execute, or prove equivalence with the production indicator. Source-shape
checks protect the shared HTF FVG slot processor and its per-slot inputs.
"""
from __future__ import annotations

import unittest
from pathlib import Path
from dataclasses import dataclass


def derive_strong_bias(
    latest_high: float, prior_high: float,
    latest_low: float, prior_low: float,
    swing_bias: int, recent_bos: bool, recent_momentum: bool,
) -> int:
    """Return +1/-1 only when structure, bias, BOS and momentum agree."""
    bullish = (
        latest_high > prior_high and latest_low > prior_low
        and swing_bias == 1 and recent_bos and recent_momentum
    )
    bearish = (
        latest_high < prior_high and latest_low < prior_low
        and swing_bias == -1 and recent_bos and recent_momentum
    )
    return 1 if bullish and not bearish else -1 if bearish and not bullish else 0


def retain_strong_regime(
    previous_direction: int,
    bullish_strong_now: bool,
    bearish_strong_now: bool,
    bullish_structure_and_evidence_fresh: bool,
    bearish_structure_and_evidence_fresh: bool,
) -> int:
    """Keep the last established regime through CHoCH while its evidence remains fresh."""
    if bullish_strong_now and not bearish_strong_now:
        return 1
    if bearish_strong_now and not bullish_strong_now:
        return -1
    if previous_direction == 1 and bullish_structure_and_evidence_fresh:
        return 1
    if previous_direction == -1 and bearish_structure_and_evidence_fresh:
        return -1
    return 0


def ordered_reversal_evidence(
    sweep_age: int | None, opposing_break_age: int | None,
    displacement_age: int | None, lookback: int,
) -> bool:
    """Ages are bars-since-event; older sweep > break > later displacement."""
    ages = (sweep_age, opposing_break_age, displacement_age)
    return (
        all(age is not None and 0 <= age <= lookback for age in ages)
        and sweep_age > opposing_break_age > displacement_age
    )


@dataclass(frozen=True)
class HtfEvidence:
    strong_bias: int  # +1 bullish, -1 bearish, 0 neutral/ambiguous
    bullish_sweep_age: int | None = None
    bearish_sweep_age: int | None = None
    bullish_opposing_break_age: int | None = None
    bearish_opposing_break_age: int | None = None
    bullish_momentum_age: int | None = None
    bearish_momentum_age: int | None = None


@dataclass(frozen=True)
class Decision:
    allowed: bool
    classification: str


def classify_setup(direction: int, evidence: HtfEvidence, filter_enabled: bool = True,
                   timeframe_valid: bool = True, lookback: int = 12,
                   allow_countertrend_scalps: bool = True) -> Decision:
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
        exceptional = ordered_reversal_evidence(
            evidence.bullish_sweep_age, evidence.bullish_opposing_break_age,
            evidence.bullish_momentum_age, lookback,
        )
    else:
        exceptional = ordered_reversal_evidence(
            evidence.bearish_sweep_age, evidence.bearish_opposing_break_age,
            evidence.bearish_momentum_age, lookback,
        )
    accepted_countertrend = exceptional and allow_countertrend_scalps
    return Decision(accepted_countertrend, "countertrend-scalp-only" if accepted_countertrend else "countertrend-rejected")


class HtfRegimeContractTests(unittest.TestCase):
    def test_strong_bullish_bias_requires_hh_hl_bos_and_momentum(self):
        self.assertEqual(derive_strong_bias(120, 110, 100, 90, 1, True, True), 1)

    def test_strong_bearish_bias_requires_ll_lh_bos_and_momentum(self):
        self.assertEqual(derive_strong_bias(100, 110, 80, 90, -1, True, True), -1)

    def test_missing_higher_high_or_higher_low_prevents_bullish_strong_bias(self):
        self.assertEqual(derive_strong_bias(105, 110, 100, 90, 1, True, True), 0)
        self.assertEqual(derive_strong_bias(120, 110, 85, 90, 1, True, True), 0)

    def test_missing_lower_low_or_lower_high_prevents_bearish_strong_bias(self):
        self.assertEqual(derive_strong_bias(115, 110, 80, 90, -1, True, True), 0)
        self.assertEqual(derive_strong_bias(100, 110, 95, 90, -1, True, True), 0)

    def test_missing_bos_or_displacement_prevents_strong_bias(self):
        self.assertEqual(derive_strong_bias(120, 110, 100, 90, 1, False, True), 0)
        self.assertEqual(derive_strong_bias(120, 110, 100, 90, 1, True, False), 0)

    def test_aligned_bullish_setup_is_continuation(self):
        self.assertEqual(classify_setup(1, HtfEvidence(strong_bias=1)).classification,
                         "htf-aligned-continuation")

    def test_aligned_bearish_setup_is_continuation(self):
        self.assertEqual(classify_setup(-1, HtfEvidence(strong_bias=-1)).classification,
                         "htf-aligned-continuation")

    def test_neutral_or_ambiguous_htf_bias_does_not_impose_countertrend_gate(self):
        self.assertTrue(classify_setup(1, HtfEvidence(strong_bias=0)).allowed)
        self.assertTrue(classify_setup(-1, HtfEvidence(strong_bias=0)).allowed)

    def test_bullish_countertrend_requires_sweep_break_then_momentum(self):
        complete = HtfEvidence(strong_bias=-1, bullish_sweep_age=5,
                               bullish_opposing_break_age=3, bullish_momentum_age=1)
        self.assertEqual(classify_setup(1, complete).classification, "countertrend-scalp-only")

    def test_bearish_countertrend_requires_sweep_break_then_momentum(self):
        complete = HtfEvidence(strong_bias=1, bearish_sweep_age=5,
                               bearish_opposing_break_age=3, bearish_momentum_age=1)
        self.assertEqual(classify_setup(-1, complete).classification, "countertrend-scalp-only")

    def test_missing_any_countertrend_evidence_rejects_setup(self):
        base = dict(bullish_sweep_age=5, bullish_opposing_break_age=3,
                    bullish_momentum_age=1)
        for field in base:
            values = dict(base)
            values[field] = None
            self.assertFalse(classify_setup(1, HtfEvidence(strong_bias=-1, **values)).allowed)

    def test_wrong_event_order_rejects_countertrend_setup(self):
        evidence = HtfEvidence(strong_bias=-1, bullish_sweep_age=2,
                               bullish_opposing_break_age=4, bullish_momentum_age=1)
        self.assertFalse(classify_setup(1, evidence).allowed)

    def test_same_bar_events_do_not_satisfy_strict_sequence(self):
        evidence = HtfEvidence(strong_bias=-1, bullish_sweep_age=3,
                               bullish_opposing_break_age=3, bullish_momentum_age=1)
        self.assertFalse(classify_setup(1, evidence).allowed)

    def test_evidence_outside_lookback_is_rejected(self):
        evidence = HtfEvidence(strong_bias=-1, bullish_sweep_age=13,
                               bullish_opposing_break_age=3, bullish_momentum_age=1)
        self.assertFalse(classify_setup(1, evidence, lookback=12).allowed)

    def test_countertrend_without_reversal_evidence_is_rejected(self):
        self.assertFalse(classify_setup(1, HtfEvidence(strong_bias=-1)).allowed)
        self.assertFalse(classify_setup(-1, HtfEvidence(strong_bias=1)).allowed)

    def test_invalid_htf_timeframe_fails_closed_when_filter_enabled(self):
        self.assertFalse(classify_setup(1, HtfEvidence(strong_bias=0),
                                        timeframe_valid=False).allowed)

    def test_disabled_filter_preserves_base_setup_classification(self):
        result = classify_setup(1, HtfEvidence(strong_bias=-1), filter_enabled=False)
        self.assertEqual(result, Decision(True, "unfiltered"))

    def test_bearish_regime_survives_opposing_choch_while_original_evidence_is_fresh(self):
        # Latest swing-break bias may flip bullish on CHoCH, but the prior
        # bearish HH/HL counterpart (LL/LH), bearish BOS and displacement
        # remain the prevailing strong regime until their support expires.
        self.assertEqual(
            retain_strong_regime(-1, False, False, False, True),
            -1,
        )

    def test_strong_regime_expires_when_its_structure_or_evidence_is_no_longer_supported(self):
        self.assertEqual(
            retain_strong_regime(-1, False, False, False, False),
            0,
        )

    def test_new_opposite_strong_structure_replaces_the_previous_regime(self):
        self.assertEqual(
            retain_strong_regime(-1, True, False, True, False),
            1,
        )

    def test_disabling_countertrend_permission_rejects_bullish_countertrend_even_with_evidence(self):
        complete = HtfEvidence(strong_bias=-1, bullish_sweep_age=5,
                               bullish_opposing_break_age=3, bullish_momentum_age=1)
        result = classify_setup(1, complete, allow_countertrend_scalps=False)
        self.assertEqual(result, Decision(False, "countertrend-rejected"))

    def test_disabling_countertrend_permission_rejects_bearish_countertrend_even_with_evidence(self):
        complete = HtfEvidence(strong_bias=1, bearish_sweep_age=5,
                               bearish_opposing_break_age=3, bearish_momentum_age=1)
        result = classify_setup(-1, complete, allow_countertrend_scalps=False)
        self.assertEqual(result, Decision(False, "countertrend-rejected"))

    def test_countertrend_permission_does_not_restrict_aligned_continuation(self):
        result = classify_setup(1, HtfEvidence(strong_bias=1),
                                allow_countertrend_scalps=False)
        self.assertEqual(result, Decision(True, "htf-aligned-continuation"))

    def test_countertrend_permission_does_not_restrict_neutral_acceptance(self):
        result = classify_setup(-1, HtfEvidence(strong_bias=0),
                                allow_countertrend_scalps=False)
        self.assertEqual(result, Decision(True, "no-strong-htf-bias"))

    def test_pine_source_has_independent_countertrend_permission_and_diagnostics(self):
        source_path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        source = source_path.read_text(encoding="utf-8")
        self.assertIn('input.bool(true, "Allow exceptional countertrend scalp setups"', source)
        self.assertIn('input.bool(true, "Show HTF acceptance / rejection diagnostics"', source)
        self.assertIn("and allowCountertrendScalps and htfStrongDirection == -1", source)
        self.assertIn("and allowCountertrendScalps and htfStrongDirection == 1", source)
        self.assertIn("BULLISH OPTION ", source)
        self.assertIn("BEARISH OPTION ", source)

    def test_htf_fvg_slots_share_source_event_processor_without_losing_slot_inputs(self):
        source_path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        source = source_path.read_text(encoding="utf-8")
        self.assertEqual(source.count("f_process_htf_fvg_source_event("), 4)
        for slot in (1, 2, 3):
            self.assertIn(f"f_process_htf_fvg_source_event(htfFvgStore, {slot}, htf{slot}IsHigher", source)
            self.assertIn(f"lastHtf{slot}FvgCreatedTime", source)
            self.assertIn(f"trackHtf{slot}Fvgs", source)
            self.assertIn(f"showHtf{slot}FvgZones", source)
        self.assertIn("sourceCreatedTime != previousCreatedTime", source)
        self.assertIn("updatedNextZoneId += 1", source)
        self.assertIn("int maxActiveZones) =>", source)
        self.assertIn("zoneVisible, maxActiveZones)", source)
        self.assertEqual(source.count("showHtf1FvgZones, showHtfFvgLabels, enableHtfFvgAlerts, nextHtfFvgId, maxActiveHtfFvgZones)"), 1)
        self.assertEqual(source.count("showHtf2FvgZones, showHtfFvgLabels, enableHtfFvgAlerts, nextHtfFvgId, maxActiveHtfFvgZones)"), 1)
        self.assertEqual(source.count("showHtf3FvgZones, showHtfFvgLabels, enableHtfFvgAlerts, nextHtfFvgId, maxActiveHtfFvgZones)"), 1)
        self.assertIn("bool showLifecycleLabels, bool sendAlerts, int nextZoneId", source)
        self.assertEqual(source.count("showHtfFvgLabels, enableHtfFvgAlerts, nextHtfFvgId, maxActiveHtfFvgZones)"), 3)
        helper = source.split("f_process_htf_fvg_source_event(", 1)[1].split("\nf_store_liquidity_level", 1)[0]
        self.assertIn("if showLifecycleLabels", helper)
        self.assertNotIn("if showHtfFvgLabels", helper)
        self.assertIn("if sendAlerts", helper)
        self.assertNotIn("if enableHtfFvgAlerts", helper)

    def test_invalid_direction_is_rejected(self):
        with self.assertRaises(ValueError):
            classify_setup(0, HtfEvidence(strong_bias=0))


if __name__ == "__main__":
    unittest.main()
