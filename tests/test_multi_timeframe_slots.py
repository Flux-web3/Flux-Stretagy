"""Three-slot multi-timeframe contracts and source guards.

Reference models verify selection/consensus rules. Source guards verify three-slot
wiring and isolated scanner state. These tests do not compile or execute Pine.
"""
from __future__ import annotations

import re
import unittest
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class TimeframeSlot:
    enabled: bool
    timeframe_seconds: int


def valid_ltf_slots(slots: list[TimeframeSlot], chart_seconds: int) -> list[bool]:
    """Entry scanners must be strictly lower than chart and unique."""
    valid: list[bool] = []
    seen: set[int] = set()
    for slot in slots:
        accepted = (
            slot.enabled
            and 0 < slot.timeframe_seconds < chart_seconds
            and slot.timeframe_seconds not in seen
        )
        valid.append(accepted)
        if accepted:
            seen.add(slot.timeframe_seconds)
    return valid


def valid_htf_slots(slots: list[TimeframeSlot], chart_seconds: int) -> list[bool]:
    """Bias slots must be strictly higher than chart and unique."""
    valid: list[bool] = []
    seen: set[int] = set()
    for slot in slots:
        accepted = (
            slot.enabled
            and slot.timeframe_seconds > chart_seconds
            and slot.timeframe_seconds not in seen
        )
        valid.append(accepted)
        if accepted:
            seen.add(slot.timeframe_seconds)
    return valid


def htf_consensus(
    directions: list[int | None],
    all_enabled_slots_valid: bool = True,
    expected_enabled_slots: int | None = None,
) -> int:
    """Strong bias requires complete, non-neutral and unanimous slot data."""
    if (
        not all_enabled_slots_valid
        or not directions
        or (expected_enabled_slots is not None and len(directions) != expected_enabled_slots)
        or any(direction not in (-1, 1) for direction in directions)
    ):
        return 0
    return directions[0] if all(direction == directions[0] for direction in directions) else 0


def projection_slot_records(timeframes: list[int]) -> list[tuple[int, int]]:
    """Repeated projection timeframes still retain distinct slot identities."""
    return [(slot, timeframe) for slot, timeframe in enumerate(timeframes, start=1)]


class MultiTimeframeSlotContractTests(unittest.TestCase):
    def test_three_entry_scanners_accept_one_two_and_three_minutes(self):
        slots = [TimeframeSlot(True, 60), TimeframeSlot(True, 120), TimeframeSlot(True, 180)]
        self.assertEqual(valid_ltf_slots(slots, 900), [True, True, True])

    def test_entry_scanners_must_be_strictly_lower_than_chart(self):
        slots = [TimeframeSlot(True, 60), TimeframeSlot(True, 900), TimeframeSlot(False, 120)]
        self.assertEqual(valid_ltf_slots(slots, 900), [True, False, False])

    def test_duplicate_entry_timeframe_rejects_later_enabled_slot(self):
        slots = [TimeframeSlot(True, 60), TimeframeSlot(True, 60), TimeframeSlot(True, 120)]
        self.assertEqual(valid_ltf_slots(slots, 300), [True, False, True])

    def test_disabled_entry_slot_does_not_reserve_its_timeframe(self):
        slots = [TimeframeSlot(False, 60), TimeframeSlot(True, 60), TimeframeSlot(True, 120)]
        self.assertEqual(valid_ltf_slots(slots, 300), [False, True, True])

    def test_three_htf_bias_slots_can_be_enabled_above_chart(self):
        slots = [TimeframeSlot(True, 3600), TimeframeSlot(True, 14400), TimeframeSlot(True, 86400)]
        self.assertEqual(valid_htf_slots(slots, 300), [True, True, True])

    def test_htf_bias_requires_unanimous_non_neutral_consensus(self):
        self.assertEqual(htf_consensus([1]), 1)
        self.assertEqual(htf_consensus([1, 1, 1]), 1)
        self.assertEqual(htf_consensus([-1, -1, -1]), -1)
        self.assertEqual(htf_consensus([1, 1, -1]), 0)
        self.assertEqual(htf_consensus([1, 0, 1]), 0)
        self.assertEqual(htf_consensus([1, 1], all_enabled_slots_valid=False), 0)

    def test_timeframe_aliases_with_equal_seconds_are_duplicates(self):
        self.assertEqual(
            valid_ltf_slots([TimeframeSlot(True, 3600), TimeframeSlot(True, 3600)], 14400),
            [True, False],
        )
        self.assertEqual(
            valid_htf_slots([TimeframeSlot(True, 86400), TimeframeSlot(True, 86400)], 300),
            [True, False],
        )

    def test_unavailable_htf_direction_is_neutral(self):
        self.assertEqual(htf_consensus([1, None]), 0)
        self.assertEqual(htf_consensus([-1, None]), 0)

    def test_consensus_requires_data_from_every_enabled_slot(self):
        self.assertEqual(htf_consensus([1, 1], expected_enabled_slots=3), 0)
        self.assertEqual(htf_consensus([1, 1, 1], expected_enabled_slots=3), 1)
        self.assertEqual(htf_consensus([1, -1, 1], expected_enabled_slots=3), 0)

    def test_three_entry_scanner_defaults_are_one_two_and_three_minutes(self):
        source = self._source()
        for slot, minute in enumerate(range(1, 4), start=1):
            self.assertIn(f'entryLowerTimeframe{slot} = input.timeframe("{minute}"', source)
        self.assertIn("Slot 1 defaults to 1m; slots 2–3 default to 2m–3m", source)

    def test_pine_duplicate_guards_use_normalized_seconds(self):
        source = self._source()
        self.assertIn(
            "timeframe.in_seconds(entryLowerTimeframe2) == timeframe.in_seconds(entryLowerTimeframe1)",
            source,
        )
        self.assertIn(
            "timeframe.in_seconds(entryLowerTimeframe3) == timeframe.in_seconds(entryLowerTimeframe2)",
            source,
        )
        self.assertIn(
            "timeframe.in_seconds(htfBiasTimeframe2) == timeframe.in_seconds(htfBiasTimeframe1)",
            source,
        )
        self.assertIn(
            "timeframe.in_seconds(htfBiasTimeframe3) == timeframe.in_seconds(htfBiasTimeframe2)",
            source,
        )

    def test_three_independent_entry_slots_have_requests_and_validity_guards(self):
        source = self._source()
        for slot in range(1, 4):
            self.assertIn(f'enableEntryLtf{slot} = input.bool(', source)
            self.assertIn(f'entryLowerTimeframe{slot} = input.timeframe(', source)
            self.assertIn(f'entryTimeframeValid{slot}', source)
            self.assertIn(f'entrySlot{slot}RequestTimeframe', source)
        self.assertEqual(source.count("request.security_lower_tf(syminfo.tickerid, entrySlot"), 3)

    def test_entry_scanners_use_one_shared_engine_with_separate_state_objects(self):
        source = self._source()
        self.assertIn("type LtfEntryScanner", source)
        self.assertIn("f_process_entry_scanner(LtfEntryScanner scannerState", source)
        for slot in range(1, 4):
            self.assertRegex(source, rf"var LtfEntryScanner entryScanner{slot} = na\b")
            self.assertIn(f"entryScanner{slot} := LtfEntryScanner.new(", source)
            self.assertIn(f"f_process_entry_scanner(entryScanner{slot}, entryTimeframeValid{slot}, entryLowerTimeframe{slot}, {slot},", source)
        self.assertEqual(source.count("var LtfEntryScanner entryScanner"), 3)
        self.assertEqual(source.count("f_process_entry_scanner(entryScanner"), 3)

    def test_scanner_state_constructors_match_udt_fields_and_allocate_all_arrays(self):
        source = self._source()
        type_body = source.split("type LtfEntryScanner\n", 1)[1].split("\n\n", 1)[0]
        array_fields = re.findall(r"^\s+array<[^>]+>\s+\w+", type_body, re.MULTILINE)
        scalar_fields = re.findall(r"^\s+(?:int|float|bool)\s+\w+", type_body, re.MULTILINE)
        self.assertEqual(len(array_fields) + len(scalar_fields), 43)

        for slot in range(1, 4):
            declaration = f"entryScanner{slot} := LtfEntryScanner.new("
            start = source.index(declaration) + len(declaration)
            depth = 1
            quoted = False
            escaped = False
            end = start
            while depth:
                char = source[end]
                if quoted:
                    if escaped:
                        escaped = False
                    elif char == "\\":
                        escaped = True
                    elif char == '"':
                        quoted = False
                elif char == '"':
                    quoted = True
                elif char == "(":
                    depth += 1
                elif char == ")":
                    depth -= 1
                end += 1

            arguments = source[start:end - 1]
            self.assertEqual(arguments.count("array.new<"), len(array_fields))
            self.assertEqual(arguments.count(","), 42)

    def test_shared_scanner_keeps_independent_pivot_sweep_fvg_and_parent_state(self):
        source = self._source()
        for field in (
            "array<int> fBullSweepSequences",
            "array<int> fBearSweepSequences",
            "array<int> fPivotTypes",
            "array<float> fPivotPrices",
            "array<int> fBullBosSequences",
            "array<int> fBearBosSequences",
            "array<int> fBullMomentumSequences",
            "array<int> fBearMomentumSequences",
            "array<int> fBullFvgSequences",
            "array<float> fBullFvgTops",
            "array<int> fBearFvgSequences",
            "array<float> fBearFvgBottoms",
            "int fLastConfirmedParentObId",
        ):
            self.assertIn(field, source)
        self.assertIn("scannerState.fLastProcessedTime", source)
        self.assertIn("scannerState.fLastConfirmedParentObId", source)
        self.assertIn("scannerState.fSequence", source)
        self.assertNotIn("scannerState.sequence", source)
        self.assertNotIn("scannerState.patternReady", source)
        self.assertNotIn("scannerState.lastProcessedTime", source)

    def test_three_htf_bias_slots_are_independent_and_require_complete_data(self):
        source = self._source()
        for slot in range(1, 4):
            self.assertIn(f'enableHtfBias{slot} = input.bool(', source)
            self.assertIn(f'htfBiasTimeframe{slot} = input.timeframe(', source)
            self.assertIn(f'HtfBiasResult htfBiasData{slot} = request.security(', source)
            self.assertIn(f'htfBias{slot}Higher', source)
        self.assertIn("htfBiasExpectedSlotCount", source)
        self.assertIn("htfBiasAllEnabledDataAvailable", source)
        self.assertIn("htfBiasConsensusConflict", source)
        self.assertIn("htfBiasHasNeutralSlot", source)

    def test_three_htf_context_slots_cover_liquidity_structure_and_fvg(self):
        source = self._source()
        self.assertIn("type HtfContext", source)
        for slot in range(1, 4):
            self.assertIn(f'trackHtf{slot}Liquidity = input.bool(', source)
            self.assertIn(f'trackHtf{slot}Structure = input.bool(', source)
            self.assertIn(f'trackHtf{slot}Fvgs = input.bool(', source)
            self.assertIn(f'HtfContext htf{slot}Raw = request.security(', source)
            # PineTS returns na for a same-timeframe UDT request; a field-wise na object is substituted.
            self.assertIn(f'HtfContext htf{slot}Data = na(htf{slot}Raw) ? HtfContext.new() : htf{slot}Raw', source)
            self.assertIn(f'lastHtf{slot}FvgCreatedTime', source)
        self.assertEqual(len(re.findall(r"HtfContext htf\dRaw = request\.security\(", source)), 3)

    def test_three_ltf_projection_streams_keep_independent_ledgers(self):
        source = self._source()
        for slot in range(1, 4):
            self.assertIn(f'trackLtf{slot}Projection = input.bool(', source)
            self.assertIn(f'ltf{slot}ProjectionTimeframe = input.timeframe(', source)
            self.assertIn(f'ltf{slot}ProjectionValid', source)
            self.assertIn(f'ltf{slot}ProjectionLastProcessed', source)
            self.assertIn(f'ltf{slot}CandidateMitigated', source)
            self.assertIn(f'ltf{slot}CandidateDirections', source)
            self.assertIn(f'f_process_ltf_fvg_candidates(ltf{slot}ProjectionTimes', source)
            self.assertEqual(source.count(f'f_associate_ltf_fvgs(ltf{slot}CandidateStore'), 1)  # Shared bullish/bearish emitter.
        self.assertEqual(source.count("request.security_lower_tf(syminfo.tickerid, ltf"), 3)

    def test_projection_slots_keep_duplicate_timeframe_identity(self):
        source = self._source()
        self.assertIn("ltfProjectedFvgSlots", source)
        self.assertIn("ltfProjectedFvgTimeframes", source)
        self.assertIn(
            "array.get(projected.slots, existingIndex) == slot and array.get(projected.sourceConfirmedTimes, existingIndex) == candidateConfirmedTime and array.get(projected.parentIds, existingIndex) == parentSetupId",
            source,
        )

    def test_dynamic_scanner_alert_identifies_runtime_slot_and_timeframe(self):
        source = self._source()
        self.assertIn('entry scanner slot " + str.tostring(scannerSlot) + " timeframe " + scannerTimeframe', source)
        self.assertIn("alert(ltfAlertMessage, alert.freq_all)", source)
        self.assertEqual(source.count("string ltfAlertMessage ="), 1)

    def test_safe_request_timeframe_fallbacks_exist_for_all_three_modules(self):
        source = self._source()
        for slot in range(1, 4):
            self.assertIn(
                f"entryTimeframeValid{slot} ? entryLowerTimeframe{slot} : timeframe.period",
                source,
            )
            self.assertIn(
                f"trackLtf{slot}Projection and ltf{slot}ProjectionValid ? ltf{slot}ProjectionTimeframe : timeframe.period",
                source,
            )
            self.assertIn(
                f"htf{slot}ContextEnabled and htf{slot}IsHigher ? htf{slot}Timeframe : timeframe.period",
                source,
            )

    def test_every_module_stops_at_three_slots(self):
        source = self._source()
        legacy = re.compile(
            r"\\b(?:htf[45]\\w*|htfBias[45]\\w*|"
            r"entryLowerTimeframe[45]|enableEntryLtf[45]|entrySlot[45]\\w*|"
            r"entryTimeframeValid[45]|entryLtf[45]\\w*|armedEntry[45]\\w*|"
            r"entryScanner[45]\\w*|trackLtf[45]\\w*|showLtf[45]\\w*|ltf[45]\\w*)\\b"
        )
        self.assertIsNone(legacy.search(source))

    def test_all_timeframe_defaults_use_valid_pine_notation(self):
        source = self._source()
        defaults = re.findall(r'input\.timeframe\(\s*"([^"]+)"', source)
        valid_format = re.compile(r'^(?:\d+|(?:\d+)?[TSDWM])$')
        self.assertTrue(defaults)
        self.assertEqual([value for value in defaults if not valid_format.fullmatch(value)], [])

    @staticmethod
    def _source() -> str:
        path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        return path.read_text(encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
