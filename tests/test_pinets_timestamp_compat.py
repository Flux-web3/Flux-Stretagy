"""Source guards for PineTS lower-timeframe timestamp compatibility.

These tests verify authored source structure only. They do not execute PineTS,
Vela, or TradingView. Platform timestamp values still require live verification.
"""
from __future__ import annotations

import unittest
from pathlib import Path


class PineTsTimestampCompatibilityTests(unittest.TestCase):
    def _source(self) -> str:
        path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        return path.read_text(encoding="utf-8")

    def test_each_entry_scanner_tuple_casts_source_time_to_int(self):
        source = self._source()
        self.assertEqual(source.count("[int(time), open, high, low, close, ta.atr(14)]"), 3)

    def test_each_projection_tuple_casts_source_open_and_close_times_to_int(self):
        source = self._source()
        self.assertEqual(source.count("[int(time), int(time_close), open, high, low, close, ta.atr(14)]"), 3)

    def test_timestamp_hardening_does_not_add_or_remove_ltf_request_slots(self):
        source = self._source()
        self.assertEqual(source.count("request.security_lower_tf(syminfo.tickerid, entrySlot"), 3)
        self.assertEqual(source.count("request.security_lower_tf(syminfo.tickerid, ltf"), 3)


if __name__ == "__main__":
    unittest.main()
