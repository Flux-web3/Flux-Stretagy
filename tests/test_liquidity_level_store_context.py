"""Structural regression checks for the single-script liquidity storage context."""
from pathlib import Path
import re
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"


class LiquidityLevelStoreContextTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = SOURCE.read_text(encoding="utf-8")

    def test_context_preserves_all_parallel_storage_arrays(self):
        expected = [
            "array<line> lines",
            "array<int> ids",
            "array<float> prices",
            "array<int> directions",
            "array<string> kinds",
            "array<string> classes",
            "array<int> states",
            "array<int> createdBars",
        ]
        match = re.search(
            r"type LiquidityLevelStore\\n(?P<body>(?:    .*\\n)+)", self.source
        )
        self.assertIsNotNone(match)
        for field in expected:
            self.assertIn(field, match.group("body"))

    def test_context_wraps_the_existing_array_references(self):
        initialization = (
            "liquidityLevelStore := LiquidityLevelStore.new("
            "liquidityLines, liquidityLevelIds, liquidityLevelPrices, "
            "liquidityLevelDirections, liquidityLevelKinds, liquidityLevelClasses, "
            "liquidityLevelStates, liquidityLevelCreatedBars)"
        )
        self.assertIn("var LiquidityLevelStore liquidityLevelStore = na", self.source)
        self.assertIn(initialization, self.source)

    def test_storage_helper_uses_context_without_changing_scalar_inputs(self):
        signature = (
            "f_store_liquidity_level(LiquidityLevelStore store, int levelId, "
            "int leftBar, float price, int direction, string kind, color lineColor, "
            "bool visible, bool showLabel, int maxCount) =>"
        )
        self.assertIn(signature, self.source)
        for field in (
            "store.lines", "store.ids", "store.prices", "store.directions",
            "store.kinds", "store.classes", "store.states", "store.createdBars",
        ):
            self.assertIn(field, self.source)

    def test_all_35_call_sites_use_the_same_context(self):
        calls = [
            line for line in self.source.splitlines()
            if "f_store_liquidity_level(" in line
            and not line.lstrip().startswith("f_store_liquidity_level(")
        ]
        self.assertEqual(len(calls), 35)
        self.assertTrue(all("f_store_liquidity_level(liquidityLevelStore," in line
                            for line in calls))
        self.assertNotIn("f_store_liquidity_level(liquidityLines,", self.source)


if __name__ == "__main__":
    unittest.main()
