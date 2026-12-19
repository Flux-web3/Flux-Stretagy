"""Independent reference contracts for Pine lifecycle/retention corrections.

These tests model specified edge cases. They do not execute Pine Script and
must not be presented as proof of production-helper equivalence. The
SourceContractTests class checks that the canonical Pine source carries each
correction in the cross-runtime form (bounded for loops, no time_close session
boundary dependency).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"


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
    current_sequence: int, max_sweep_age: int, max_pattern_bars: int, pivot_length: int = 0
) -> int:
    # p0 can precede the current confirmation by the pattern span plus the pivot delay.
    return current_sequence - max_sweep_age - max_pattern_bars - pivot_length


def ltf_sweep_sequence_retained(
    sweep_sequence: int, current_sequence: int, max_sweep_age: int, max_pattern_bars: int,
    pivot_length: int = 0,
) -> bool:
    return sweep_sequence >= ltf_sweep_retention_floor(
        current_sequence, max_sweep_age, max_pattern_bars, pivot_length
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
    open_minute: int, bar_minutes: int, session: str, open_in_session: bool
) -> bool:
    """Mirror f_session_containment: minutes-of-day arithmetic on the session string."""
    end_hm = int(session[5:9])
    end_minute = end_hm // 100 * 60 + end_hm % 100
    minutes_to_end = (end_minute - open_minute + 1440) % 1440
    return open_in_session and bar_minutes <= (minutes_to_end or 1440)


def session_start_straddled(open_minute: int, bar_minutes: int, session: str, open_in_session: bool) -> bool:
    start_hm = int(session[0:4])
    start_minute = start_hm // 100 * 60 + start_hm % 100
    minutes_to_start = (start_minute - open_minute + 1440) % 1440
    return not open_in_session and 0 < minutes_to_start < bar_minutes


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
        # 4H 16:00-20:00 candle against a 08:00-17:00 session.
        self.assertFalse(chart_bar_fully_inside_session(16 * 60, 240, "0800-1700", True))

    def test_fully_contained_session_candle_is_aggregated(self):
        self.assertTrue(chart_bar_fully_inside_session(12 * 60, 240, "0800-1700", True))

    def test_last_hour_ending_exactly_at_session_end_is_aggregated(self):
        # PineTS time_close(session) drops this candle; the arithmetic must keep it.
        self.assertTrue(chart_bar_fully_inside_session(16 * 60, 60, "0800-1700", True))

    def test_overnight_session_containment_wraps_midnight(self):
        self.assertTrue(chart_bar_fully_inside_session(23 * 60, 240, "2200-0700", True))
        self.assertFalse(chart_bar_fully_inside_session(4 * 60, 240, "2200-0700", True))

    def test_candle_straddling_session_start_is_flagged_as_misaligned(self):
        self.assertTrue(session_start_straddled(6 * 60, 180, "0800-1700", False))
        self.assertFalse(session_start_straddled(4 * 60, 240, "0800-1700", False))

    def test_pivot_history_covers_largest_configured_lookback(self):
        self.assertEqual(effective_pivot_history(1000, 5000, 2000), 5000)


class SourceContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = SOURCE.read_text(encoding="utf-8")

    def test_htf_sweep_is_classified_before_structure_events(self):
        body = self.source.split("f_confirmed_htf_bias(", 1)[1]
        self.assertLess(body.index("bool bullishSweep ="), body.index("bool bullishEvent ="))
        self.assertIn("(upWick and not twoSided and not bearishSweep) or upClose", body)
        self.assertIn("(downWick and not twoSided and not bullishSweep) or downClose", body)

    def test_parent_bos_is_sampled_at_leg_endpoints_without_event_cap(self):
        self.assertIn("int barsSinceBullishParentBos = ta.barssince(bullishParentBosEvent)", self.source)
        self.assertIn("barsSinceBullishParentBos[firstLegEndOffset]", self.source)
        self.assertIn("bullBosAgeAtSecondLegEnd <= b3 - b2", self.source)
        self.assertNotIn("maxBreakMemory", self.source)
        self.assertNotIn("bullBreakBars", self.source)

    def test_parent_anchor_uses_independent_ledger_and_pivot_lineage(self):
        self.assertIn("var array<int> bullishParentAnchorSweepIds = na", self.source)
        self.assertIn("int bullishAnchorSweepId = array.get(dlBullAnchorSweepIds, n - 4)", self.source)
        self.assertIn("bullishAnchorSweepValid and bullFirstLegMomentumOk", self.source)
        self.assertNotIn("for sweepIndex = array.size(actionableSweepIds) - 1 to 0", self.source)

    def test_session_containment_does_not_depend_on_time_close_session_boundary(self):
        self.assertIn("f_session_containment(string sess, string days, string tz) =>", self.source)
        self.assertIsNone(re.search(r"time_close\(\s*timeframe\.period\s*,", self.source))
        self.assertIn("sessionBoundaryWarningShown := true", self.source)

    def test_lifecycle_corrections_are_present(self):
        self.assertIn("entryObOffset > maxFirstLegEntryBlockLifeBars and obInitialState == 0", self.source)
        lifecycle = self.source.split("bool entryObTouched = low <= entryObTop and high >= entryObBottom", 1)[1]
        self.assertLess(lifecycle.index("if entryObExpired"), lifecycle.index("else if optionBProtectedBroken"))
        self.assertIn('blockBreakRule == "Wick" ? low[postTargetOffset] < sourceBottom : close[postTargetOffset] < sourceBottom', self.source)
        self.assertIn("effectiveMitigationPivotHistory), 0)", self.source)

    def test_ltf_scanner_uses_age_based_retention_and_p0_sweep_age(self):
        self.assertIn("f_evict_stale_sequences(scannerState.fBullSweepSequences, oldestEligibleSweepSequence)", self.source)
        self.assertIn("referenceSequence - candidateSequence <= maxAge", self.source)
        self.assertIn("f_latest_sequence_within_age(directionalSweepSequences, p0Sequence, maxEntryTimeframeSweepAgeBars)", self.source)
        self.assertNotIn("array.size(scannerState.fBullBosSequences) - (50)", self.source)

    def test_no_explicit_negative_for_steps_for_pinets(self):
        # PineTS 0.13.1 increments `by -1` loops forever; implicit descending loops work.
        self.assertIsNone(re.search(r"\bfor\b[^\n]*\bby\s*-", self.source))


    def test_inline_input_rows_only_title_first_input(self):
        rows = {}
        for line_number, line in enumerate(self.source.splitlines(), start=1):
            if "inline" not in line or "input." not in line:
                continue
            group_match = re.search(r'\bgroup\s*=\s*([A-Za-z_]\w*|"[^"]+")', line)
            inline_match = re.search(r'\binline\s*=\s*"([^"]+)"', line)
            title_match = re.search(r'\binput\.\w+\s*\([^,]*,\s*"([^"]*)"', line)
            if not (group_match and inline_match and title_match):
                continue
            key = (group_match.group(1), inline_match.group(1))
            rows.setdefault(key, []).append((line_number, title_match.group(1)))

        self.assertGreater(len(rows), 0, "The source must contain inline input rows")
        for key, inputs in rows.items():
            with self.subTest(group=key[0], inline=key[1]):
                self.assertTrue(inputs[0][1], f"First input title must be non-empty: {inputs[0]}")
                for line_number, title in inputs[1:]:
                    self.assertEqual(
                        title,
                        "",
                        f"Only the first input on inline row {key} may have a title (line {line_number})",
                    )


if __name__ == "__main__":
    unittest.main()
