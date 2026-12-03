from __future__ import annotations

import re
import unittest
from pathlib import Path


SOURCE = Path("pine/liquidity_structure_engine.pine")


class PineDeclarationOrderTests(unittest.TestCase):
    def test_entry_scanner_global_dependencies_precede_processor(self):
        source = SOURCE.read_text(encoding="utf-8")
        processor = source.index("f_process_entry_scanner(")
        names = (
            "firstLegEntryObIds",
            "firstLegEntryObParentSetupIds",
            "firstLegEntryObParentSweepIds",
            "firstLegEntryObLegNumbers",
            "firstLegEntryObScalpOnly",
            "firstLegEntryObProtectedExtremes",
            "firstLegEntryObDirections",
            "firstLegEntryObTops",
            "firstLegEntryObBottoms",
            "firstLegEntryObCreatedBars",
            "firstLegEntryObResolutionBars",
            "firstLegEntryObStates",
        )
        for name in names:
            with self.subTest(name=name):
                match = re.search(
                    rf"^var array<[^>]+> {re.escape(name)} =",
                    source,
                    re.MULTILINE,
                )
                self.assertIsNotNone(match, f"Missing declaration for {name}")
                self.assertLess(match.start(), processor, f"{name} is declared after its first function use")


if __name__ == "__main__":
    unittest.main()
