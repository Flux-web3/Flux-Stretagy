"""Structural regression for the direction-aware first-leg FVG scanner."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "pine" / "liquidity_structure_engine.pine"


class FirstLegFvgScannerRefactorTests(unittest.TestCase):
    def test_one_directional_branch_preserves_gap_and_mitigation_sides(self):
        source = SOURCE.read_text(encoding="utf-8")
        start = source.index("f_scan_first_leg(")
        end = source.index("\n\n// Analyze a leg once", start)
        helper = source[start:end]
        self.assertIn("patternDirection == 1 ? low[offset] : low[offset + 2]", helper)
        self.assertIn("patternDirection == 1 ? high[offset + 2] : high[offset]", helper)
        self.assertIn("patternDirection == 1 ? low[checkOffset] <= midpoint : high[checkOffset] >= midpoint", helper)
        self.assertIn("array.push(directions, patternDirection)", helper)
        self.assertIn("array.shift(directions)", helper)
        self.assertNotIn("bullGap", helper)
        self.assertNotIn("bearGap", helper)
        self.assertNotIn("_velaTrimCount11", helper)
        self.assertNotIn("_velaTrimCount12", helper)


if __name__ == "__main__":
    unittest.main()
