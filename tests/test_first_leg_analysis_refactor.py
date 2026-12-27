"""Structural regression for the fused momentum and entry-OB scan."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "pine" / "liquidity_structure_engine.pine"


class FirstLegAnalysisRefactorTests(unittest.TestCase):
    def test_single_directional_pass_returns_momentum_and_origin_ob(self):
        source = SOURCE.read_text(encoding="utf-8")
        self.assertEqual(source.count("f_analyze_first_leg("), 5)
        self.assertNotIn("f_first_leg_momentum(", source)
        self.assertNotIn("f_find_first_leg_origin_ob(", source)
        self.assertIn("directionalGap := direction == 1 ? low[offset] > high[offset + 2] : low[offset + 2] > high[offset]", source)
        self.assertIn("if na(impulseStartBar) and displacement", source)
        self.assertIn("if na(impulseStartBar) and directionalGap", source)
        self.assertIn("originSearchStart = math.max(math.max(firstBar - 1, impulseStartBar - 20), bar_index - 4997)", source)
        self.assertIn("bool opposingCandle = direction == 1 ? close[candidateOffset] < open[candidateOffset] : close[candidateOffset] > open[candidateOffset]", source)


if __name__ == "__main__":
    unittest.main()
