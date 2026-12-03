"""Regression tests for LTF source-candle event ordering.

These tests provide an independent reference model and a static source-order guard.
They do not compile or execute Pine Script; TradingView remains the runtime authority.
"""
from __future__ import annotations

import unittest
from dataclasses import dataclass
from pathlib import Path


@dataclass
class PivotReferences:
    last_high: float | None
    last_low: float | None
    high_broken: bool = False
    low_broken: bool = False
    high_swept: bool = False
    low_swept: bool = False
    bias: int = 0


def process_source_bar(
    state: PivotReferences,
    direction: int,
    high: float,
    low: float,
    close: float,
    *,
    newly_confirmed_high: float | None = None,
    newly_confirmed_low: float | None = None,
) -> dict[str, bool]:
    """Evaluate events against existing references, then install a new pivot."""
    events = {
        "bullish_sweep": False,
        "bearish_sweep": False,
        "bullish_bos": False,
        "bearish_bos": False,
    }

    # Match the Pine scanner's required causal order: old-reference events first.
    if (
        direction == 1
        and state.last_low is not None
        and not state.low_broken
        and not state.low_swept
        and low < state.last_low
        and close > state.last_low
    ):
        events["bullish_sweep"] = True
        state.low_swept = True

    if (
        direction == -1
        and state.last_high is not None
        and not state.high_broken
        and not state.high_swept
        and high > state.last_high
        and close < state.last_high
    ):
        events["bearish_sweep"] = True
        state.high_swept = True

    bullish_break = (
        state.last_high is not None
        and not state.high_broken
        and close > state.last_high
    )
    bearish_break = (
        state.last_low is not None
        and not state.low_broken
        and close < state.last_low
    )

    if bullish_break:
        events["bullish_bos"] = state.bias != -1
        state.bias = 1
        state.high_broken = True
    if bearish_break:
        events["bearish_bos"] = state.bias != 1
        state.bias = -1
        state.low_broken = True

    # The pivot becomes the active reference only after this bar's old-reference
    # events have been captured. It is eligible for events starting next bar.
    if newly_confirmed_high is not None:
        state.last_high = newly_confirmed_high
        state.high_broken = False
        state.high_swept = False
    if newly_confirmed_low is not None:
        state.last_low = newly_confirmed_low
        state.low_broken = False
        state.low_swept = False

    return events


class LtfEntryEventOrderTests(unittest.TestCase):
    def test_bullish_sweep_uses_old_low_before_new_low_replaces_it(self):
        state = PivotReferences(last_high=120.0, last_low=100.0)
        events = process_source_bar(
            state, 1, high=115.0, low=95.0, close=105.0,
            newly_confirmed_low=90.0,
        )
        self.assertTrue(events["bullish_sweep"])
        self.assertEqual(state.last_low, 90.0)
        self.assertFalse(state.low_swept)

    def test_bearish_sweep_uses_old_high_before_new_high_replaces_it(self):
        state = PivotReferences(last_high=100.0, last_low=80.0)
        events = process_source_bar(
            state, -1, high=105.0, low=85.0, close=95.0,
            newly_confirmed_high=110.0,
        )
        self.assertTrue(events["bearish_sweep"])
        self.assertEqual(state.last_high, 110.0)
        self.assertFalse(state.high_swept)

    def test_bullish_bos_uses_old_high_before_new_high_replaces_it(self):
        state = PivotReferences(last_high=100.0, last_low=80.0)
        events = process_source_bar(
            state, 1, high=108.0, low=96.0, close=105.0,
            newly_confirmed_high=110.0,
        )
        self.assertTrue(events["bullish_bos"])
        self.assertEqual(state.last_high, 110.0)
        self.assertFalse(state.high_broken)

    def test_bearish_bos_uses_old_low_before_new_low_replaces_it(self):
        state = PivotReferences(last_high=120.0, last_low=100.0)
        events = process_source_bar(
            state, -1, high=104.0, low=92.0, close=95.0,
            newly_confirmed_low=90.0,
        )
        self.assertTrue(events["bearish_bos"])
        self.assertEqual(state.last_low, 90.0)
        self.assertFalse(state.low_broken)

    def test_new_high_is_not_used_to_retroactively_classify_same_bar(self):
        state = PivotReferences(last_high=100.0, last_low=80.0)
        events = process_source_bar(
            state, 1, high=108.0, low=96.0, close=105.0,
            newly_confirmed_high=110.0,
        )
        self.assertTrue(events["bullish_bos"])  # Existing 100 reference.
        self.assertGreater(state.last_high, 105.0)  # New pivot follows this bar.

    def test_new_low_is_not_used_to_retroactively_classify_same_bar(self):
        state = PivotReferences(last_high=120.0, last_low=100.0)
        events = process_source_bar(
            state, 1, high=105.0, low=95.0, close=102.0,
            newly_confirmed_low=90.0,
        )
        self.assertTrue(events["bullish_sweep"])  # Existing 100 reference.
        self.assertLess(state.last_low, 95.0)  # New pivot follows this bar.

    def test_already_consumed_old_reference_does_not_create_a_second_event(self):
        state = PivotReferences(
            last_high=100.0, last_low=80.0,
            high_broken=True, low_swept=True,
        )
        events = process_source_bar(
            state, 1, high=110.0, low=75.0, close=105.0,
            newly_confirmed_low=70.0,
        )
        self.assertFalse(events["bullish_sweep"])
        self.assertFalse(events["bullish_bos"])
        self.assertEqual(state.last_low, 70.0)
        self.assertFalse(state.low_swept)

    def test_pine_source_processes_events_before_installing_new_pivots(self):
        source_path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        source = source_path.read_text(encoding="utf-8")
        scanner_start = source.index("f_process_entry_scanner(LtfEntryScanner scannerState")
        scanner_end = source.index("string htfBias1RequestTimeframe", scanner_start)
        scanner = source[scanner_start:scanner_end]

        bullish_sweep = scanner.index("bool lowerBullSweep =")
        bearish_sweep = scanner.index("bool lowerBearSweep =")
        bullish_bos = scanner.index("bool lowerBullBreak =")
        bearish_bos = scanner.index("bool lowerBearBreak =")
        install_high = scanner.index("scannerState.fLastPivotHigh := centerHigh")
        install_low = scanner.index("scannerState.fLastPivotLow := centerLow")
        four_pivot_pattern = scanner.index("// Four confirmed pivots define the lower-timeframe two-leg pattern")

        self.assertLess(bullish_sweep, install_high)
        self.assertLess(bearish_sweep, install_low)
        self.assertLess(bullish_bos, install_high)
        self.assertLess(bearish_bos, install_low)
        self.assertLess(install_high, four_pivot_pattern)
        self.assertLess(install_low, four_pivot_pattern)


if __name__ == "__main__":
    unittest.main()
