"""Regression tests for the shared Pine session-liquidity lifecycle.

The Python model covers start/update/end transitions; source contracts verify
that all four Pine sessions use the shared implementation in publication order.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"


@dataclass(frozen=True)
class SessionSlotState:
    running_high: float | None = None
    running_low: float | None = None
    opening_price: float | None = None
    start_bar: int | None = None


def process_session_slot(
    state: SessionSlotState,
    *,
    enabled: bool,
    session_start: bool,
    session_end: bool,
    in_session: bool,
    bar_index: int,
    high: float,
    low: float,
    open_price: float,
    track_opens: bool,
    track_extremes: bool,
    next_id: int,
    session_name: str,
) -> tuple[SessionSlotState, int, list[tuple[int, str, float, int, int]]]:
    """Independent reference for one session slot.

    Published tuples are (id, kind, price, direction, origin_bar).
    """
    if not enabled:
        return state, next_id, []

    running_high = state.running_high
    running_low = state.running_low
    opening_price = state.opening_price
    start_bar = state.start_bar
    published: list[tuple[int, str, float, int, int]] = []

    if session_start:
        running_high = high
        running_low = low
        opening_price = open_price
        start_bar = bar_index
        if track_opens:
            published.append((next_id, f"{session_name} Open", opening_price, 0, bar_index))
            next_id += 1
    elif in_session:
        running_high = max(running_high if running_high is not None else high, high)
        running_low = min(running_low if running_low is not None else low, low)

    if session_end:
        if track_extremes and running_high is not None and running_low is not None:
            origin = start_bar if start_bar is not None else bar_index
            published.append((next_id, f"{session_name} High", running_high, 1, origin))
            next_id += 1
            published.append((next_id, f"{session_name} Low", running_low, -1, origin))
            next_id += 1
        running_high = None
        running_low = None
        opening_price = None
        start_bar = None

    return SessionSlotState(running_high, running_low, opening_price, start_bar), next_id, published


class SessionLiquidityRefactorTests(unittest.TestCase):
    def test_pine_routes_all_four_sessions_through_one_processor_in_order(self):
        source = SOURCE.read_text(encoding="utf-8")
        self.assertEqual(source.count("f_process_session_liquidity_slot("), 5)
        calls = (
            "f_process_session_liquidity_slot(true, asiaSessionStart, asiaSessionEnd, inAsiaNow,",
            "f_process_session_liquidity_slot(true, londonSessionStart, londonSessionEnd, inLondonNow,",
            "f_process_session_liquidity_slot(true, newYorkSessionStart, newYorkSessionEnd, inNewYorkNow,",
            "f_process_session_liquidity_slot(trackLondonNewYorkOverlap, overlapSessionStart, overlapSessionEnd, inLondonNewYorkOverlap,",
        )
        positions = [source.index(call) for call in calls]
        self.assertEqual(positions, sorted(positions))
        helper = source.split("f_process_session_liquidity_slot(", 1)[1].split(
            "\nf_process_session_liquidity(", 1
        )[0]
        self.assertIn("if barstate.isconfirmed and slotEnabled", helper)
        self.assertIn("else if inSession", helper)
        self.assertIn("if sessionEnd", helper)
        self.assertIn("if trackSessionOpens", helper)
        self.assertIn("if trackSessionExtremes", helper)
        self.assertIn('sessionName + " Open"', helper)
        self.assertIn('sessionName + " High"', helper)
        self.assertIn('sessionName + " Low"', helper)
        self.assertIn("nextLiquidityLevelId += 1", helper)

    def test_session_start_publishes_open_and_captures_range_origin(self):
        state, next_id, published = process_session_slot(
            SessionSlotState(),
            enabled=True,
            session_start=True,
            session_end=False,
            in_session=True,
            bar_index=12,
            high=1.205,
            low=1.198,
            open_price=1.201,
            track_opens=True,
            track_extremes=True,
            next_id=40,
            session_name="London",
        )
        self.assertEqual(state, SessionSlotState(1.205, 1.198, 1.201, 12))
        self.assertEqual(published, [(40, "London Open", 1.201, 0, 12)])
        self.assertEqual(next_id, 41)

    def test_session_end_publishes_high_then_low_and_clears_state(self):
        initial = SessionSlotState(1.215, 1.195, 1.202, 12)
        state, next_id, published = process_session_slot(
            initial,
            enabled=True,
            session_start=False,
            session_end=True,
            in_session=False,
            bar_index=80,
            high=1.210,
            low=1.200,
            open_price=1.205,
            track_opens=True,
            track_extremes=True,
            next_id=90,
            session_name="Asia",
        )
        self.assertEqual(
            published,
            [
                (90, "Asia High", 1.215, 1, 12),
                (91, "Asia Low", 1.195, -1, 12),
            ],
        )
        self.assertEqual(next_id, 92)
        self.assertEqual(state, SessionSlotState())

    def test_disabled_overlap_slot_preserves_state_without_publications(self):
        initial = SessionSlotState(1.3, 1.2, 1.25, 15)
        state, next_id, published = process_session_slot(
            initial,
            enabled=False,
            session_start=True,
            session_end=True,
            in_session=True,
            bar_index=30,
            high=1.4,
            low=1.1,
            open_price=1.35,
            track_opens=True,
            track_extremes=True,
            next_id=100,
            session_name="London / NY Overlap",
        )
        self.assertEqual(state, initial)
        self.assertEqual(next_id, 100)
        self.assertEqual(published, [])

    def test_start_and_end_on_same_bar_preserves_open_high_low_order(self):
        state, next_id, published = process_session_slot(
            SessionSlotState(),
            enabled=True,
            session_start=True,
            session_end=True,
            in_session=False,
            bar_index=55,
            high=1.5,
            low=1.4,
            open_price=1.45,
            track_opens=True,
            track_extremes=True,
            next_id=7,
            session_name="New York",
        )
        self.assertEqual(
            published,
            [
                (7, "New York Open", 1.45, 0, 55),
                (8, "New York High", 1.5, 1, 55),
                (9, "New York Low", 1.4, -1, 55),
            ],
        )
        self.assertEqual(next_id, 10)
        self.assertEqual(state, SessionSlotState())


if __name__ == "__main__":
    unittest.main()
