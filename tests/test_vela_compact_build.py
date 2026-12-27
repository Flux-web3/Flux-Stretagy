from __future__ import annotations

import contextlib
import io
import sys
import unittest
from unittest import mock

from scripts.build_vela_compact import MAX_CHARS, OUTPUT, PINE_RESERVED, SOURCE, TRADINGVIEW_OUTPUT, build_mapping, minify


class VelaCompactBuildTests(unittest.TestCase):
    def test_version_directive_is_preserved_as_first_line(self):
        compact = minify('//@version=6\nint longName = 1\n')
        self.assertTrue(compact.startswith('//@version=6\n'))

    def test_strings_are_preserved_and_comments_are_removed(self):
        source = (
            '//@version=6\n'
            '// a removable comment\n'
            'makeLabel(x) => "text // stays literal " + str.tostring(x)\n'
            'int longValue = makeLabel(3)\n'
        )
        compact = minify(source)
        self.assertIn('"text // stays literal "', compact)
        self.assertNotIn("removable comment", compact)
        self.assertNotIn("longValue", compact)
        self.assertNotIn("makeLabel", compact)

    def test_builtin_namespace_members_are_not_renamed_on_name_collision(self):
        source = (
            "//@version=6\n"
            "float atr = ta.atr(14)\n"
            "float price = input.price(0.0, \"Price\")\n"
            "float localAverage = ta.ema(atr, 10)\n"
            "type Sample\n"
            "    float atr\n"
            "sampleMethod(Sample sample) => sample.atr + ta.atr(14)\n"
        )
        compact = minify(source)
        self.assertIn("ta.atr(14)", compact)
        self.assertIn("input.price(0.0,", compact)
        self.assertNotIn("sample.atr", compact)

    def test_aliases_use_two_characters_without_reserved_word_collisions(self):
        mapping = build_mapping(SOURCE.read_text(encoding="utf-8"))
        self.assertTrue(mapping)
        self.assertTrue(all(len(alias) == 2 for alias in mapping.values()))
        self.assertFalse(set(mapping.values()) & PINE_RESERVED)
        self.assertEqual(len(set(mapping.values())), len(mapping))

    def test_current_committed_export_is_reproducible_and_within_limit(self):
        source = SOURCE.read_text(encoding="utf-8")
        compact = minify(source)
        self.assertLessEqual(len(compact), MAX_CHARS)
        self.assertEqual(OUTPUT.read_text(encoding="utf-8"), compact)


    def test_tradingview_deliverables_are_generated_from_canonical_source(self):
        # TradingView limits compiled tokens (CE10117), not identifier length: the readable
        # source is split into an indicator plus an imported library (see
        # tests/test_tradingview_library_split.py for the behaviour-preservation contract).
        from scripts.build_tradingview_split import LIBRARY_OUTPUT, build

        indicator, library, _ = build(SOURCE.read_text(encoding="utf-8"))
        self.assertEqual(TRADINGVIEW_OUTPUT.read_text(encoding="utf-8"), indicator)
        self.assertEqual(LIBRARY_OUTPUT.read_text(encoding="utf-8"), library)

    def test_combined_check_covers_vela_primary_and_fallback_files(self):
        from scripts import build_vela_compact as builder

        reported = {}
        with mock.patch.object(builder, "stale_outputs", side_effect=lambda outputs: reported.update(outputs) or ["x is stale"]), \
                mock.patch.object(sys, "argv", ["build_vela_compact.py", "--check"]), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(builder.main(), 1)
        self.assertEqual(len(reported), 5)
        self.assertEqual(sum("fallback" in path.name for path in reported), 2)


if __name__ == "__main__":
    unittest.main()
