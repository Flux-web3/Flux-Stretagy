"""Reference contract tests for five-slot multi-timeframe configuration.

The independent models verify timeframe selection/consensus rules. Static source
guards ensure every configured slot has its own source stream and state/parent
association path. They do not compile or execute Pine Script.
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
    """Enabled entry scanners must be strictly lower than chart and unique."""
    valid: list[bool] = []
    seen: set[int] = set()
    for slot in slots:
        slot_valid = (
            slot.enabled
            and slot.timeframe_seconds > 0
            and slot.timeframe_seconds < chart_seconds
            and slot.timeframe_seconds not in seen
        )
        valid.append(slot_valid)
        if slot_valid:
            seen.add(slot.timeframe_seconds)
    return valid


def valid_htf_slots(slots: list[TimeframeSlot], chart_seconds: int) -> list[bool]:
    """Enabled bias slots must be strictly higher than chart and unique."""
    valid: list[bool] = []
    seen: set[int] = set()
    for slot in slots:
        slot_valid = (
            slot.enabled
            and slot.timeframe_seconds > chart_seconds
            and slot.timeframe_seconds not in seen
        )
        valid.append(slot_valid)
        if slot_valid:
            seen.add(slot.timeframe_seconds)
    return valid


def htf_consensus(
    directions: list[int | None],
    all_enabled_slots_valid: bool = True,
    expected_enabled_slots: int | None = None,
) -> int:
    """Return strong direction only when every enabled HTF slot is available and agrees."""
    if (
        not all_enabled_slots_valid
        or not directions
        or (expected_enabled_slots is not None and len(directions) != expected_enabled_slots)
        or any(d not in (-1, 1) for d in directions)
    ):
        return 0
    if all(d == directions[0] for d in directions):
        return directions[0]
    return 0


def projection_slot_records(
    selected_timeframes: list[int],
) -> list[tuple[int, int]]:
    """Repeated projection timeframes remain separate slot identities."""
    return [(slot, timeframe) for slot, timeframe in enumerate(selected_timeframes, start=1)]


class MultiTimeframeSlotContractTests(unittest.TestCase):
    def test_five_entry_scanners_can_scan_one_to_five_minutes_independently(self):
        slots = [TimeframeSlot(True, 60), TimeframeSlot(True, 120),
                 TimeframeSlot(True, 180), TimeframeSlot(True, 240),
                 TimeframeSlot(True, 300)]
        self.assertEqual(valid_ltf_slots(slots, 900), [True] * 5)

    def test_entry_scanners_must_be_strictly_lower_than_chart(self):
        slots = [TimeframeSlot(True, 60), TimeframeSlot(True, 300),
                 TimeframeSlot(True, 900), TimeframeSlot(False, 120),
                 TimeframeSlot(True, 1800)]
        self.assertEqual(valid_ltf_slots(slots, 900),
                         [True, True, False, False, False])

    def test_duplicate_enabled_entry_timeframe_rejects_later_slot(self):
        slots = [TimeframeSlot(True, 60), TimeframeSlot(True, 60),
                 TimeframeSlot(True, 120)]
        self.assertEqual(valid_ltf_slots(slots, 300), [True, False, True])

    def test_disabled_entry_slot_does_not_reserve_its_timeframe(self):
        slots = [TimeframeSlot(False, 60), TimeframeSlot(True, 60)]
        self.assertEqual(valid_ltf_slots(slots, 300), [False, True])

    def test_five_htf_slots_can_be_enabled_when_all_exceed_chart_timeframe(self):
        slots = [TimeframeSlot(True, 900), TimeframeSlot(True, 3600),
                 TimeframeSlot(True, 14400), TimeframeSlot(True, 86400),
                 TimeframeSlot(True, 604800)]
        self.assertEqual(valid_htf_slots(slots, 300), [True] * 5)

    def test_htf_bias_requires_strict_consensus_across_all_enabled_slots(self):
        self.assertEqual(htf_consensus([1]), 1)
        self.assertEqual(htf_consensus([1, 1, 1, 1, 1]), 1)
        self.assertEqual(htf_consensus([-1, -1, -1]), -1)
        self.assertEqual(htf_consensus([1, 1, -1]), 0)
        self.assertEqual(htf_consensus([1, 0, 1]), 0)
        self.assertEqual(htf_consensus([1, 1], all_enabled_slots_valid=False), 0)

    def test_timeframe_aliases_with_equal_seconds_are_duplicates(self):
        # Inputs such as "60" and "1H" normalize to the same 3,600 seconds.
        self.assertEqual(
            valid_ltf_slots([TimeframeSlot(True, 3600), TimeframeSlot(True, 3600)], 14400),
            [True, False],
        )
        self.assertEqual(
            valid_htf_slots([TimeframeSlot(True, 86400), TimeframeSlot(True, 86400)], 300),
            [True, False],
        )

    def test_unavailable_htf_direction_is_treated_as_neutral(self):
        self.assertEqual(htf_consensus([1, None]), 0)
        self.assertEqual(htf_consensus([-1, None]), 0)

    def test_pine_duplicate_guards_compare_normalized_seconds(self):
        source = self._source()
        self.assertIn("timeframe.in_seconds(entryLowerTimeframe2) == timeframe.in_seconds(entryLowerTimeframe1)", source)
        self.assertIn("timeframe.in_seconds(entryLowerTimeframe5) == timeframe.in_seconds(entryLowerTimeframe4)", source)
        self.assertIn("timeframe.in_seconds(htfBiasTimeframe2) == timeframe.in_seconds(htfBiasTimeframe1)", source)
        self.assertIn("timeframe.in_seconds(htfBiasTimeframe5) == timeframe.in_seconds(htfBiasTimeframe4)", source)

    def test_pine_neutralizes_unavailable_htf_slot_direction(self):
        source = self._source()
        self.assertIn("if na(slotDirection) or slotDirection == 0", source)

    def test_htf_consensus_requires_data_from_every_enabled_bias_slot(self):
        self.assertEqual(htf_consensus([1, 1], expected_enabled_slots=2), 1)
        self.assertEqual(htf_consensus([1], expected_enabled_slots=2), 0)
        self.assertEqual(htf_consensus([1, -1], expected_enabled_slots=2), 0)
        self.assertEqual(htf_consensus([1, 1, 1, 1], expected_enabled_slots=5), 0)
        self.assertEqual(htf_consensus([1, 1, 1, 1, 1], expected_enabled_slots=5), 1)

    def test_entry_scanner_defaults_are_ordered_from_one_to_five_minutes(self):
        source = self._source()
        for slot, minute in enumerate(range(1, 6), start=1):
            self.assertIn(
                f'entryLowerTimeframe{slot} = input.timeframe("{minute}"',
                source,
            )
        self.assertIn("Slot 1 defaults to 1m; slots 2–5 default to 2m–5m", source)

    def test_strong_htf_bias_requires_complete_slot_data(self):
        source = self._source()
        self.assertIn("htfBiasExpectedSlotCount", source)
        self.assertIn(
            "htfBiasAllEnabledDataAvailable = array.size(htfBiasDirections) == htfBiasExpectedSlotCount",
            source,
        )
        self.assertIn(
            "htfBiasConfigurationValid and htfBiasAllEnabledDataAvailable",
            source,
        )

    def test_neutral_or_conflicting_htf_context_does_not_create_directional_bias(self):
        self.assertEqual(htf_consensus([0, 0]), 0)
        self.assertEqual(htf_consensus([1, -1]), 0)
        self.assertEqual(htf_consensus([-1, 1, -1]), 0)

    def test_projection_slots_remain_independent_even_when_timeframes_repeat(self):
        records = projection_slot_records([60, 180, 180, 300, 300])
        self.assertEqual(records[1], (2, 180))
        self.assertEqual(records[2], (3, 180))
        self.assertNotEqual(records[1][0], records[2][0])
        self.assertNotEqual(records[3][0], records[4][0])

    def test_pine_exposes_five_independent_entry_scanner_controls_and_requests(self):
        source = self._source()
        for slot in range(1, 6):
            self.assertIn(f'enableEntryLtf{slot} = input.bool(', source)
            self.assertIn(f'entryLowerTimeframe{slot} = input.timeframe(', source)
            self.assertIn(f'entryTimeframeValid{slot}', source)
            self.assertIn(f'entryLtf{slot if slot > 1 else ""}Times', source)
            self.assertIn(f'armedEntry{slot if slot > 1 else ""}Direction', source)
            self.assertIn(f'entry scanner slot {slot} timeframe', source)
            self.assertIn(f'entrySlot{slot}RequestTimeframe', source)
        self.assertEqual(source.count("request.security_lower_tf(syminfo.tickerid, entrySlot"), 5)

    def test_every_entry_scanner_has_independent_state_and_parent_confirmation_storage(self):
        source = self._source()
        for slot in range(1, 6):
            suffix = "" if slot == 1 else str(slot)
            self.assertIn(f"entryLtf{suffix}LastProcessedTime", source)
            self.assertIn(f"entryLtf{suffix}LastConfirmedParentObId", source)
            self.assertIn(f"entryLtf{suffix}BullSweepSequences", source)
            self.assertIn(f"entryLtf{suffix}BearSweepSequences", source)

    def test_pine_exposes_five_independent_htf_bias_and_consensus_slots(self):
        source = self._source()
        for slot in range(1, 6):
            self.assertIn(f'enableHtfBias{slot} = input.bool(', source)
            self.assertIn(f'htfBiasTimeframe{slot} = input.timeframe(', source)
            self.assertIn(f'htfBiasData{slot} := request.security(', source)
            self.assertIn(f'htfBias{slot}Higher', source)
        self.assertIn("htfBiasConsensusConflict", source)
        self.assertIn("htfBiasHasNeutralSlot", source)
        self.assertIn("not htfBiasConsensusConflict and not htfBiasHasNeutralSlot", source)

    def test_pine_exposes_five_htf_context_slots_with_udt_requests(self):
        source = self._source()
        self.assertIn("type HtfContext", source)
        self.assertIn("type HtfBiasResult", source)
        for slot in range(1, 6):
            self.assertIn(f'trackHtf{slot}Liquidity = input.bool(', source)
            self.assertIn(f'trackHtf{slot}Structure = input.bool(', source)
            self.assertIn(f'trackHtf{slot}Fvgs = input.bool(', source)
            self.assertIn(f'HtfContext htf{slot}Data = request.security(', source)
            self.assertIn(f'lastHtf{slot}FvgCreatedTime', source)
        self.assertEqual(source.count("HtfContext htf"), 5)

    def test_pine_exposes_five_ltf_projection_streams_and_associations_for_both_directions(self):
        source = self._source()
        for slot in range(1, 6):
            self.assertIn(f'trackLtf{slot}Projection = input.bool(', source)
            self.assertIn(f'ltf{slot}ProjectionTimeframe = input.timeframe(', source)
            self.assertIn(f'ltf{slot}ProjectionValid', source)
            self.assertIn(f'ltf{slot}ProjectionLastProcessed', source)
            self.assertIn(f'ltf{slot}CandidateMitigated', source)
            self.assertIn(f'ltf{slot}CandidateDirections', source)
            self.assertIn(f'f_process_ltf_fvg_candidates(ltf{slot}ProjectionTimes', source)
            self.assertEqual(source.count(f'f_associate_ltf_fvgs(ltf{slot}CandidateDirections'), 2)
        self.assertEqual(source.count("request.security_lower_tf(syminfo.tickerid, ltf"), 5)

    def test_ltf_projection_slots_preserve_duplicate_timeframe_identity(self):
        source = self._source()
        self.assertIn("ltfProjectedFvgSlots", source)
        self.assertIn("ltfProjectedFvgTimeframes", source)
        self.assertIn("array.get(projectedSlots, existingIndex) == slot and array.get(projectedSourceConfirmedTimes, existingIndex) == candidateConfirmedTime and array.get(projectedParentIds, existingIndex) == parentSetupId", source)

    def test_entry_duplicate_guards_do_not_reference_forward_declared_validity_flags(self):
        lines = self._source().splitlines()
        for slot in range(2, 6):
            duplicate_index = next(
                i for i, line in enumerate(lines)
                if line.strip().startswith(f"bool entrySlot{slot}Duplicate =")
            )
            duplicate_line = lines[duplicate_index]
            for prior_slot in range(1, slot):
                lower_index = next(
                    i for i, line in enumerate(lines)
                    if line.strip().startswith(f"bool entrySlot{prior_slot}Lower =")
                )
                self.assertLess(lower_index, duplicate_index)
                self.assertNotIn(f"entryTimeframeValid{prior_slot}", duplicate_line)
                self.assertIn(f"enableEntryLtf{prior_slot}", duplicate_line)
                self.assertIn(f"entrySlot{prior_slot}Lower", duplicate_line)
            validity_index = next(
                i for i, line in enumerate(lines)
                if line.strip().startswith(f"bool entryTimeframeValid{slot} =")
            )
            self.assertLess(duplicate_index, validity_index)

    def test_htf_bias_slot_duplicate_detection_uses_normalized_seconds(self):
        slots = [TimeframeSlot(True, 14400), TimeframeSlot(True, 14400),
                 TimeframeSlot(True, 86400)]
        self.assertEqual(valid_htf_slots(slots, 300), [True, False, True])
        source = self._source()
        for slot in range(2, 6):
            line = next(x for x in source.splitlines()
                        if x.strip().startswith(f"bool htfBias{slot}Duplicate ="))
            self.assertIn("timeframe.in_seconds(", line)

    def test_entry_slot_defaults_are_ordered_from_one_to_five_minutes(self):
        source = self._source()
        expected = {1: '"1"', 2: '"2"', 3: '"3"', 4: '"4"', 5: '"5"'}
        for slot, timeframe in expected.items():
            line = next(x for x in source.splitlines()
                        if x.startswith(f"string entryLowerTimeframe{slot} ="))
            self.assertIn(f"input.timeframe({timeframe}", line)

    def test_disabled_or_invalid_slots_use_safe_chart_timeframe_fallbacks(self):
        source = self._source()
        for slot in range(1, 6):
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
            self.assertIn(
                f"enableHtfRegimeFilter and enableHtfBias{slot} and htfBias{slot}Higher",
                source,
            )

    def test_all_htf_context_slots_report_invalid_fvg_only_timeframes(self):
        source = self._source()
        for slot in range(1, 6):
            diagnostic = next(
                line.strip() for line in source.splitlines()
                if line.strip().startswith(f"if (trackHtf{slot}Liquidity or trackHtf{slot}Structure")
            )
            self.assertIn(f"trackHtf{slot}Fvgs", diagnostic)
            self.assertIn(f"not htf{slot}IsHigher", diagnostic)
    def test_htf_fvg_lifecycle_preserves_each_slot_identity(self):
        source = self._source()
        lines = source.splitlines()
        for slot in range(1, 6):
            line = next(
                row.strip() for row in lines
                if row.strip().startswith("f_store_htf_fvg(")
                and f"htf{slot}FvgId" in row
            )
            self.assertIn(f"htf{slot}FvgId, {slot},", line)
    def test_dynamic_entry_alerts_report_their_own_slot_and_timeframe(self):
        source = self._source()
        for slot in range(1, 6):
            self.assertIn(
                f'entry scanner slot {slot} timeframe " + entryLowerTimeframe{slot}',
                source,
            )
        self.assertEqual(source.count("string ltfAlertMessage ="), 5)

    def test_five_slot_request_budget_and_tuple_structure_are_explicit(self):
        source = self._source()
        self.assertEqual(source.count("HtfContext htf"), 5)
        self.assertEqual(source.count("request.security_lower_tf(syminfo.tickerid, entrySlot"), 5)
        self.assertEqual(source.count("request.security_lower_tf(syminfo.tickerid, ltf"), 5)
        self.assertIn("HtfBiasResult.new", source)
        self.assertIn("HtfContext.new", source)

    def test_all_five_entry_scanner_bodies_are_the_same_isolated_engine(self):
        source = self._source()
        lines = source.splitlines()
        starts = [
            index for index, line in enumerate(lines)
            if line.strip() == "// Lower-timeframe entry engine."
        ]
        self.assertEqual(len(starts), 5)

        diagnostics_start = next(
            index for index, line in enumerate(lines)
            if line.startswith("if barstate.isfirst and enableHtfRegimeFilter and not htfBiasIsHigher")
        )
        normalized_blocks = []
        for slot_index, start in enumerate(starts):
            end = starts[slot_index + 1] if slot_index < 4 else diagnostics_start
            block = "\n".join(lines[start:end]).strip()
            block = re.sub(r"entryLtf\d*", "entryLtf", block)
            block = re.sub(r"armedEntry\d*", "armedEntry", block)
            block = re.sub(r"entryLowerTimeframe\d", "entryLowerTimeframe", block)
            block = re.sub(r"entryTimeframeValid\d", "entryTimeframeValid", block)
            block = re.sub(r"entry scanner slot \d timeframe", "entry scanner slot N timeframe", block)
            block = re.sub(r"// Independent LTF entry scanner slot \d+", "// Independent LTF entry scanner slot N", block)
            block = re.sub(r"\n\n// Independent LTF entry scanner slot N\.\s*$", "", block)
            normalized_blocks.append(block)

        for block in normalized_blocks[1:]:
            self.assertEqual(block, normalized_blocks[0])

    @staticmethod
    def _source() -> str:
        path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        return path.read_text(encoding="utf-8")


    def test_hour_timeframe_defaults_use_minutes_not_an_invalid_h_suffix(self):
        source = self._source()
        self.assertIn('input.timeframe("720", "Timeframe 5"', source)
        self.assertIn('input.timeframe("720", "Timeframe 4"', source)
        defaults = re.findall(r'input\.timeframe\(\s*"([^"]+)"', source)
        valid_format = re.compile(r'^(?:\d+|(?:\d+)?[TSDWM])$')
        invalid_defaults = [timeframe for timeframe in defaults if not valid_format.fullmatch(timeframe)]
        self.assertTrue(defaults)
        self.assertEqual(invalid_defaults, [])


if __name__ == "__main__":
    unittest.main()
