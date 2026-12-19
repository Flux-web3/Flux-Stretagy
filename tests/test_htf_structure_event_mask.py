"""Regression tests for the shared HTF swing/internal event-mask processor."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"


@dataclass(frozen=True)
class StructureEventState:
    high_wick_done: bool = False
    high_close_done: bool = False
    low_wick_done: bool = False
    low_close_done: bool = False
    bias: int = 0


def process_structure_event(
    state: StructureEventState,
    *,
    pivot_high_event: float | None,
    pivot_low_event: float | None,
    latest_high: float | None,
    latest_low: float | None,
    high: float,
    low: float,
    close: float,
) -> tuple[StructureEventState, int]:
    """Python reference preserving the Pine state machine's exact event order."""
    high_wick_done = False if pivot_high_event is not None else state.high_wick_done
    high_close_done = False if pivot_high_event is not None else state.high_close_done
    low_wick_done = False if pivot_low_event is not None else state.low_wick_done
    low_close_done = False if pivot_low_event is not None else state.low_close_done

    wick_up = latest_high is not None and not high_wick_done and high > latest_high
    close_up = latest_high is not None and not high_close_done and close > latest_high
    wick_down = latest_low is not None and not low_wick_done and low < latest_low
    close_down = latest_low is not None and not low_close_done and close < latest_low
    bias_before = state.bias
    two_sided_wick = wick_up and wick_down
    event_mask = 0
    bias = state.bias

    if wick_up:
        high_wick_done = True
        if not two_sided_wick:
            event_mask += 16 if bias_before == -1 else 1
            bias = 1
    if close_up:
        high_close_done = True
        event_mask += 32 if bias_before == -1 else 2
        bias = 1
    if wick_down:
        low_wick_done = True
        if not two_sided_wick:
            event_mask += 64 if bias_before == 1 else 4
            bias = -1
    if close_down:
        low_close_done = True
        event_mask += 128 if bias_before == 1 else 8
        bias = -1
    if two_sided_wick:
        event_mask += 256

    return (
        StructureEventState(
            high_wick_done,
            high_close_done,
            low_wick_done,
            low_close_done,
            bias,
        ),
        event_mask,
    )


class HtfStructureEventMaskTests(unittest.TestCase):
    def test_pine_uses_two_distinct_calls_to_one_stateful_helper(self):
        source = SOURCE.read_text(encoding="utf-8")
        self.assertEqual(source.count("f_htf_structure_event_mask("), 3)
        self.assertIn(
            "f_htf_structure_event_mask(pivotHigh, pivotLow, latestHigh, latestLow)",
            source,
        )
        self.assertIn(
            "f_htf_structure_event_mask(internalPivotHigh, internalPivotLow, latestInternalHigh, latestInternalLow)",
            source,
        )
        helper = source.split("f_htf_structure_event_mask(", 1)[1].split(
            "\nf_confirmed_htf_context(", 1
        )[0]
        for declaration in (
            "var bool highWickDone = false",
            "var bool highCloseDone = false",
            "var bool lowWickDone = false",
            "var bool lowCloseDone = false",
            "var int structureBias = 0",
        ):
            self.assertIn(declaration, helper)
        self.assertIn("eventMask += 256", helper)

    def test_bullish_wick_bos_is_marked_once(self):
        state, mask = process_structure_event(
            StructureEventState(), pivot_high_event=None, pivot_low_event=None,
            latest_high=110, latest_low=90, high=111, low=95, close=105,
        )
        self.assertEqual(mask, 1)
        self.assertEqual(state.bias, 1)
        repeated, repeated_mask = process_structure_event(
            state, pivot_high_event=None, pivot_low_event=None,
            latest_high=110, latest_low=90, high=112, low=95, close=105,
        )
        self.assertEqual(repeated_mask, 0)
        self.assertTrue(repeated.high_wick_done)

    def test_bullish_wick_against_bearish_bias_is_choch(self):
        state, mask = process_structure_event(
            StructureEventState(bias=-1), pivot_high_event=None, pivot_low_event=None,
            latest_high=110, latest_low=90, high=111, low=95, close=105,
        )
        self.assertEqual(mask, 16)
        self.assertEqual(state.bias, 1)

    def test_bearish_wick_against_bullish_bias_is_choch(self):
        state, mask = process_structure_event(
            StructureEventState(bias=1), pivot_high_event=None, pivot_low_event=None,
            latest_high=110, latest_low=90, high=109, low=89, close=100,
        )
        self.assertEqual(mask, 64)
        self.assertEqual(state.bias, -1)

    def test_two_sided_wick_is_ambiguous_and_does_not_flip_bias(self):
        state, mask = process_structure_event(
            StructureEventState(bias=1), pivot_high_event=None, pivot_low_event=None,
            latest_high=110, latest_low=90, high=112, low=88, close=100,
        )
        self.assertEqual(mask, 256)
        self.assertEqual(state.bias, 1)
        self.assertTrue(state.high_wick_done)
        self.assertTrue(state.low_wick_done)

    def test_new_confirmed_pivot_resets_its_own_wick_and_close_flags(self):
        initial = StructureEventState(
            high_wick_done=True, high_close_done=True,
            low_wick_done=True, low_close_done=True, bias=0,
        )
        state, mask = process_structure_event(
            initial, pivot_high_event=111, pivot_low_event=89,
            latest_high=110, latest_low=90, high=112, low=88, close=100,
        )
        self.assertEqual(mask, 256)
        self.assertTrue(state.high_wick_done)
        self.assertTrue(state.low_wick_done)
        self.assertFalse(state.high_close_done)
        self.assertFalse(state.low_close_done)

    def test_up_close_event_uses_pre_bar_bias_and_sets_bullish_bias(self):
        state, mask = process_structure_event(
            StructureEventState(bias=-1), pivot_high_event=None, pivot_low_event=None,
            latest_high=110, latest_low=90, high=112, low=95, close=111,
        )
        self.assertEqual(mask, 48)  # Opposing wick CHoCH (16) + close CHoCH (32).
        self.assertEqual(state.bias, 1)


if __name__ == "__main__":
    unittest.main()
