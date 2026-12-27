"""Structural regression for the shared Option B protected-extreme scan."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "pine" / "liquidity_structure_engine.pine"


class SecondLegProtectionRefactorTests(unittest.TestCase):
    def test_one_direction_aware_scan_preserves_both_extreme_rules(self):
        source = SOURCE.read_text(encoding="utf-8")
        self.assertEqual(source.count("f_second_leg_extreme_protected("), 3)
        self.assertIn("f_second_leg_extreme_protected(1, b2, v2)", source)
        self.assertIn("f_second_leg_extreme_protected(-1, b2, v2)", source)
        self.assertIn("protectionOffset <= maxProtectedSecondLegBars and protectionOffset <= 4997", source)
        self.assertIn("direction == 1 ? low[protectOffset] < pivotPrice : high[protectOffset] > pivotPrice", source)
        self.assertNotIn("bullSecondLegProtectionOffset", source)
        self.assertNotIn("bearSecondLegProtectionOffset", source)


if __name__ == "__main__":
    unittest.main()
