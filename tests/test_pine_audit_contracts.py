"""Independent reference contracts for Pine lifecycle/retention corrections.

These tests model specified edge cases. They do not execute Pine Script and
must not be presented as proof of production-helper equivalence.
"""
from __future__ import annotations

from dataclasses import dataclass
import unittest


@dataclass(frozen=True)
class AnchorSweep:
    sweep_id: int
    direction: int  # +1 bullish (sell-side sweep), -1 bearish (buy-side sweep)
    bar: int
    top: float
    bottom: float
    state: int = 0  # 0 active, 1 mitigated, 2 invalidated, 3 expired


def select_parent_anchor(
    events: list[AnchorSweep], direction: int, p0_bar: int, max_age: int
) -> AnchorSweep | None:
    eligible = [
        event
        for event in events
        if event.direction == direction
        and event.bar <= p0_bar
        and p0_bar - event.bar <= max_age
        and event.state in (0, 1)
    ]
    return max(eligible, key=lambda event: (event.bar, event.sweep_id), default=None)


def record_latest_sweep_for_bar(
    events: list[AnchorSweep], candidate: AnchorSweep
) -> list[AnchorSweep]:
    """Model one latest source event per direction per host bar."""
    for index in range(len(events) - 1, -1, -1):
        prior = events[index]
        if prior.bar < candidate.bar:
            break
        if prior.bar == candidate.bar and prior.direction == candidate.direction:
            if candidate.sweep_id > prior.sweep_id:
                events[index] = candidate
            return events
    events.append(candidate)
    return events


def transition_anchor_state(
    event: AnchorSweep,
    *,
    current_bar: int,
    low: float,
    high: float,
    max_life: int,
    mitigation_ratio: float,
) -> AnchorSweep:
    if event.state != 0 or current_bar <= event.bar:
        return event
    age = current_bar - event.bar
    invalidated = low < event.bottom if event.direction == 1 else high > event.top
    expired = age > max_life
    height = event.top - event.bottom
    mitigation_level = (
        event.top - height * mitigation_ratio
        if event.direction == 1
        else event.bottom + height * mitigation_ratio
    )
    mitigated = low <= mitigation_level if event.direction == 1 else high >= mitigation_level
    state = 2 if invalidated else 3 if expired else 1 if mitigated else 0
    return AnchorSweep(
        event.sweep_id, event.direction, event.bar,
        event.top, event.bottom, state
    )


def ltf_sweep_age_eligible(sweep_sequence: int, p0_sequence: int, max_age: int) -> bool:
    return 0 <= p0_sequence - sweep_sequence <= max_age


def ltf_sweep_retention_floor(
    current_sequence: int, max_sweep_age: int, max_pattern_bars: int
) -> int:
    return current_sequence - max_sweep_age - max_pattern_bars


def ltf_sweep_sequence_retained(
    sweep_sequence: int, current_sequence: int, max_sweep_age: int, max_pattern_bars: int
) -> bool:
    return sweep_sequence >= ltf_sweep_retention_floor(
        current_sequence, max_sweep_age, max_pattern_bars
    )


def promoted_open_anchor_eligible(
    kind: str, sweep_direction: int, expected_direction: int
) -> bool:
    promoted = "Intermediate" in kind or "Long-term" in kind
    is_open = "Open" in kind
    return promoted and is_open and sweep_direction == expected_direction


def entry_ob_terminal_state(
    *,
    age: int,
    max_life: int,
    protected_broken: bool,
    invalidated: bool,
    touched: bool,
) -> int:
    """State codes: 0 waiting, 1 retested, 2 invalidated, 3 expired."""
    if age > max_life:
        return 3
    if protected_broken or invalidated:
        return 2
    if touched:
        return 1
    return 0


def retrospective_source_invalidated(
    *,
    direction: int,
    boundary_rule: str,
    top: float,
    bottom: float,
    low: float,
    high: float,
    close: float,
) -> bool:
    if direction == 1:
        return low < bottom if boundary_rule == "Wick" else close < bottom
    return high > top if boundary_rule == "Wick" else close > top


def chart_bar_fully_inside_session(
    chart_open: int,
    chart_close: int,
    session_bar_open: int | None,
    session_bar_close: int | None,
) -> bool:
    return (
        session_bar_open is not None
        and session_bar_close is not None
        and chart_open == session_bar_open
        and chart_close == session_bar_close
    )


def effective_pivot_history(base: int, equal_pool_lookback: int, origin_scan: int) -> int:
    return max(base, equal_pool_lookback, origin_scan)


class ParentAnchorHistoryTests(unittest.TestCase):
    def test_anchor_selection_is_independent_of_visible_zone_cap(self):
        # The original sweep is the only one at/before p0. Later zone creation
        # evicts its drawing record from a 50-zone display cap before p3 confirms.
        visible_zones = list(range(151, 201))
        events = [
            AnchorSweep(100, 1, 1000, 100.0, 98.0, 0),
            *[AnchorSweep(i, 1, 1000 + (i - 100), 101.0, 99.0, 0) for i in range(101, 201)],
        ]
        selected = select_parent_anchor(events, 1, 1000, 500)
        self.assertEqual(selected.sweep_id, 100)
        self.assertNotIn(selected.sweep_id, visible_zones)

    def test_parent_anchor_lookup_uses_sweep_at_or_before_p0(self):
        events = [
            AnchorSweep(10, 1, 95, 100, 98, 0),
            AnchorSweep(11, 1, 101, 101, 99, 0),
        ]
        selected = select_parent_anchor(events, 1, 100, 20)
        self.assertEqual(selected.sweep_id, 10)

    def test_parent_anchor_accepts_exact_maximum_age(self):
        event = AnchorSweep(10, 1, 100, 100, 98, 0)
        self.assertEqual(select_parent_anchor([event], 1, 120, 20), event)

    def test_parent_anchor_rejects_sweep_one_bar_older_than_window(self):
        event = AnchorSweep(10, 1, 100, 100, 98, 0)
        self.assertIsNone(select_parent_anchor([event], 1, 121, 20))

    def test_parent_anchor_rejects_invalidated_and_expired_events(self):
        events = [
            AnchorSweep(10, 1, 100, 100, 98, 2),
            AnchorSweep(11, 1, 101, 100, 98, 3),
        ]
        self.assertIsNone(select_parent_anchor(events, 1, 110, 50))

    def test_mitigated_event_remains_anchor_eligible(self):
        event = AnchorSweep(10, 1, 100, 100, 98, 1)
        self.assertEqual(select_parent_anchor([event], 1, 110, 20), event)

    def test_latest_same_bar_sweep_replaces_prior_same_direction_event(self):
        events = [AnchorSweep(10, 1, 100, 100, 98, 0)]
        record_latest_sweep_for_bar(events, AnchorSweep(11, 1, 100, 101, 99, 0))
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].sweep_id, 11)
        self.assertEqual(events[0].top, 101)

    def test_directions_on_same_bar_remain_independent(self):
        events = [AnchorSweep(10, 1, 100, 100, 98, 0)]
        record_latest_sweep_for_bar(events, AnchorSweep(11, -1, 100, 102, 100, 0))
        self.assertEqual(len(events), 2)
        self.assertEqual(select_parent_anchor(events, 1, 100, 5).sweep_id, 10)
        self.assertEqual(select_parent_anchor(events, -1, 100, 5).sweep_id, 11)

    def test_bullish_anchor_invalidation_has_priority_over_mitigation(self):
        event = AnchorSweep(1, 1, 10, 100, 98, 0)
        changed = transition_anchor_state(
            event, current_bar=11, low=97, high=101, max_life=20, mitigation_ratio=0.5
        )
        self.assertEqual(changed.state, 2)

    def test_bearish_anchor_invalidation_has_priority_over_expiry(self):
        event = AnchorSweep(1, -1, 10, 102, 100, 0)
        changed = transition_anchor_state(
            event, current_bar=31, low=99, high=103, max_life=20, mitigation_ratio=0.5
        )
        self.assertEqual(changed.state, 2)


class LtfSweepAgeTests(unittest.TestCase):
    def test_sweep_freshness_is_measured_at_p0_not_p3_confirmation(self):
        sweep, p0, p3, max_age = 100, 150, 300, 60
        self.assertTrue(ltf_sweep_age_eligible(sweep, p0, max_age))
        self.assertFalse(ltf_sweep_age_eligible(sweep, p3, max_age))

    def test_sweep_after_p0_is_rejected_even_if_recent_at_p3(self):
        self.assertFalse(ltf_sweep_age_eligible(151, 150, 60))

    def test_retention_floor_includes_full_pattern_span(self):
        self.assertEqual(ltf_sweep_retention_floor(1000, 200, 1200), -400)

    def test_sweep_at_retention_floor_is_not_pruned(self):
        current, sweep_age, pattern_span = 1000, 200, 1200
        floor = ltf_sweep_retention_floor(current, sweep_age, pattern_span)
        self.assertTrue(ltf_sweep_sequence_retained(floor, current, sweep_age, pattern_span))

    def test_one_sequence_older_than_retention_floor_is_pruned(self):
        current, sweep_age, pattern_span = 1000, 200, 1200
        floor = ltf_sweep_retention_floor(current, sweep_age, pattern_span)
        self.assertFalse(ltf_sweep_sequence_retained(floor - 1, current, sweep_age, pattern_span))

    def test_promoted_custom_open_can_anchor_bullish_sweep(self):
        self.assertTrue(
            promoted_open_anchor_eligible("Intermediate Custom Open · session ref", 1, 1)
        )

    def test_promoted_custom_open_can_anchor_bearish_sweep(self):
        self.assertTrue(
            promoted_open_anchor_eligible("Long-term Custom Open · session ref", -1, -1)
        )

    def test_context_only_custom_open_cannot_anchor_parent_setup(self):
        self.assertFalse(promoted_open_anchor_eligible("Custom Open · session ref", 1, 1))

    def test_custom_open_sweep_cannot_anchor_the_wrong_direction(self):
        self.assertFalse(
            promoted_open_anchor_eligible("Intermediate Custom Open · session ref", -1, 1)
        )


class LifecycleAndHistoryTests(unittest.TestCase):
    def test_entry_ob_expiry_precedes_late_touch(self):
        self.assertEqual(
            entry_ob_terminal_state(
                age=301, max_life=300, protected_broken=False,
                invalidated=False, touched=True
            ),
            3,
        )

    def test_entry_ob_expiry_precedes_late_invalidation(self):
        self.assertEqual(
            entry_ob_terminal_state(
                age=301, max_life=300, protected_broken=True,
                invalidated=True, touched=False
            ),
            3,
        )

    def test_entry_ob_interaction_inside_lifetime_is_preserved(self):
        self.assertEqual(
            entry_ob_terminal_state(
                age=300, max_life=300, protected_broken=False,
                invalidated=False, touched=True
            ),
            1,
        )

    def test_retrospective_mitigation_close_rule_ignores_wick_only_break(self):
        self.assertFalse(
            retrospective_source_invalidated(
                direction=1, boundary_rule="Close", top=102, bottom=100,
                low=99, high=103, close=101
            )
        )

    def test_retrospective_mitigation_wick_rule_detects_wick_only_break(self):
        self.assertTrue(
            retrospective_source_invalidated(
                direction=1, boundary_rule="Wick", top=102, bottom=100,
                low=99, high=103, close=101
            )
        )

    def test_partial_session_candle_is_not_aggregated(self):
        self.assertFalse(chart_bar_fully_inside_session(590, 610, 600, 610))

    def test_fully_contained_session_candle_is_aggregated(self):
        self.assertTrue(chart_bar_fully_inside_session(600, 610, 600, 610))

    def test_pivot_history_covers_largest_configured_lookback(self):
        self.assertEqual(effective_pivot_history(1000, 5000, 2000), 5000)


if __name__ == "__main__":
    unittest.main()
