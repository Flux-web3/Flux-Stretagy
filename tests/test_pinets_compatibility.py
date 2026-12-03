"""Source contracts for the Vela/PineTS compatibility layer.

These checks prevent known cross-runtime hazards from returning. They do not
compile Pine or replace TradingView/Vela chart-runtime validation.
"""
from __future__ import annotations

import re
import unittest
from pathlib import Path

from scripts.static_audit import count_calls, mask_comments_and_strings


SOURCE = Path("pine/liquidity_structure_engine.pine")


class PineTsCompatibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.source = SOURCE.read_text(encoding="utf-8")
        cls.masked, cls.lexical_errors = mask_comments_and_strings(cls.source)

    def test_source_has_no_unsupported_while_loops(self):
        self.assertEqual(self.lexical_errors, [])
        self.assertEqual(count_calls(self.masked, r"\\bwhile\\s+"), 0)

    def test_all_persistent_arrays_are_lazily_initialized_once(self):
        declarations = re.findall(
            r"^\\s*var\\s+array<([^>]+)>\\s+([A-Za-z_]\\w*)\\s*=\\s*na\\b",
            self.masked,
            re.MULTILINE,
        )
        initializers = re.findall(
            r"^\\s*([A-Za-z_]\\w*)\\s*:=\\s*array\\.new<([^>]+)>\\s*\\(",
            self.masked,
            re.MULTILINE,
        )
        declared = {name: element_type for element_type, name in declarations}
        initialized = {name: element_type for name, element_type in initializers}
        self.assertEqual(len(declared), 195)
        self.assertEqual(declared, initialized)
        self.assertEqual(
            count_calls(self.masked, r"\\bif\\s+barstate\\.isfirst\\b"),
            4,
        )

    def test_three_scanner_states_are_allocated_once(self):
        self.assertEqual(
            count_calls(
                self.masked,
                r"\\bvar\\s+LtfEntryScanner\\s+entryScanner[1-3]\\s*=\\s*na",
            ),
            3,
        )
        self.assertEqual(
            count_calls(
                self.masked,
                r"\\bentryScanner[1-3]\\s*:=\\s*LtfEntryScanner\\.new\\s*\\(",
            ),
            3,
        )

    def test_ltf_request_timestamps_are_numeric(self):
        entry_timestamps = re.findall(
            r"request\\.security_lower_tf\\s*\\(\\s*syminfo\\.tickerid\\s*,"
            r"\\s*entrySlot[1-3]RequestTimeframe\\s*,\\s*\\[\\s*int\\(time\\)",
            self.masked,
        )
        projection_timestamps = re.findall(
            r"request\\.security_lower_tf\\s*\\(\\s*syminfo\\.tickerid\\s*,"
            r"\\s*ltf[1-3]ProjectionRequestTimeframe\\s*,\\s*\\[\\s*int\\(time\\)"
            r"\\s*,\\s*int\\(time_close\\)",
            self.masked,
        )
        self.assertEqual(len(entry_timestamps), 3)
        self.assertEqual(len(projection_timestamps), 3)

    def test_htf_bias_requests_are_top_level_and_keep_the_neutral_fallback_gate(self):
        requests = re.findall(
            r"^HtfBiasResult\\s+htfBiasData[1-3]\\s*=\\s*request\\.security\\s*\\(",
            self.masked,
            re.MULTILINE,
        )
        self.assertEqual(len(requests), 3)
        for slot in range(1, 4):
            self.assertIn(
                f"enableHtfRegimeFilter and enableHtfBias{slot}",
                self.source,
            )

    def test_alert_and_request_footprint_is_preserved(self):
        self.assertEqual(count_calls(self.masked, r"\\balertcondition\\s*\\("), 64)
        self.assertEqual(count_calls(self.masked, r"\\balert\\s*\\("), 6)
        self.assertEqual(count_calls(self.masked, r"\\brequest\\.security\\s*\\("), 14)
        self.assertEqual(count_calls(self.masked, r"\\brequest\\.security_lower_tf\\s*\\("), 6)
        self.assertEqual(count_calls(self.masked, r"\\binput\\.(?:bool|color|float|int|price|session|string|timeframe)\\s*\\("), 194)

    def test_strategy_rule_engines_remain_present(self):
        required = (
            "setupQualificationPath",
            "Option A",
            "Option B",
            "f_confirmed_htf_bias",
            "allowCountertrendScalps",
            "f_process_entry_scanner",
            "maxEntryStopLossUnits",
            "f_process_ltf_fvg_candidates",
            "f_associate_ltf_fvgs",
            "breakerBoxes",
            "mitigationBoxes",
            "actionableSweepBoxes",
            "firstLegFvgBoxes",
            "secondLegFvgBoxes",
        )
        for signature in required:
            with self.subTest(signature=signature):
                self.assertIn(signature, self.source)


if __name__ == "__main__":
    unittest.main()
