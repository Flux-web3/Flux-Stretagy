"""Contract tests for the TradingView indicator + core library split (CE10117 remedy).

TradingView rejected the single-file script with CE10117 (127,953 compiled tokens against
100,256). Imported library code does not count toward the importing script's limit, so the
TradingView deliverable is generated as an indicator plus a library. These tests prove the split
is a purely syntactic, behaviour-preserving transform of the canonical source. They do not
compile Pine: native TradingView compilation remains the release gate.
"""
from __future__ import annotations

import re
import unittest

from scripts.build_tradingview_split import (
    INDICATOR_OUTPUT,
    LIBRARY_ALIAS,
    LIBRARY_NAME,
    LIBRARY_OUTPUT,
    SOURCE,
    USERNAME_PLACEHOLDER,
    analyse,
    build,
    code_tokens,
    lex,
    split_top_level_commas,
    split_units,
)

CANONICAL = SOURCE.read_text(encoding="utf-8")
INDICATOR = INDICATOR_OUTPUT.read_text(encoding="utf-8")
LIBRARY = LIBRARY_OUTPUT.read_text(encoding="utf-8")
ANALYSIS = analyse(CANONICAL)

# Calibration from two native TradingView results on this script: 134,860 IL tokens at
# d320953 (42,678 lexical tokens) and 127,953 at 701256d (40,243): 3.16-3.18 IL per lexical
# token. The guard below is a regression proxy, not a compiler measurement.
IL_PER_LEXICAL_TOKEN = 3.18
TRADINGVIEW_TOKEN_LIMIT = 100_256


def strip_injections(text: str, extras: dict[str, list[str]], alias: str | None) -> str:
    """Undo the split: drop the alias prefix and the injected leading arguments."""
    prefix = rf"(?:{alias}\.)?" if alias else ""
    for name, names in extras.items():
        if names:
            joined = re.escape(", ".join(names))
            text = re.sub(rf"(?<![\w.]){prefix}{name}\({joined}(?:, |(?=\)))", f"{name}(", text)
        elif alias:
            text = re.sub(rf"(?<![\w.]){alias}\.{name}\(", f"{name}(", text)
    if alias:
        text = re.sub(rf"(?<![\w.]){alias}\.(?=[A-Za-z_])", "", text)
    return text


class TradingViewSplitGenerationTests(unittest.TestCase):
    def test_committed_outputs_are_reproducible_from_canonical_source(self):
        indicator, library, _ = build(CANONICAL)
        self.assertEqual(INDICATOR, indicator)
        self.assertEqual(LIBRARY, library)

    def test_indicator_imports_library_with_placeholder_username(self):
        lines = INDICATOR.split("\n")
        self.assertEqual(lines[0], "//@version=6")
        self.assertEqual(lines[4], f"import {USERNAME_PLACEHOLDER}/{LIBRARY_NAME}/1 as {LIBRARY_ALIAS}")
        self.assertTrue(lines[3].startswith("indicator("), "import must follow the declaration statement")
        self.assertNotIn("library(", INDICATOR)

    def test_library_is_pure_types_and_functions(self):
        units = split_units(LIBRARY)
        self.assertEqual(units[0].lines[0], "//@version=6")
        declarations = [unit.lines[0] for unit in units[1:] if not unit.lines[0].startswith("//")]
        self.assertEqual(declarations[0], f'library("{LIBRARY_NAME}", overlay=true)')
        for head in declarations[1:]:
            self.assertRegex(head, r"^(export type \w+|(export )?\w+\(.*\) =>)", head[:80])
        code = "".join(value for kind, value, _, _ in lex(LIBRARY) if kind not in ("comment",))
        for forbidden in ("input.", "request.", "indicator(", "alertcondition(", "plot("):
            self.assertNotIn(forbidden, code)

    def test_every_type_moves_and_is_exported(self):
        self.assertTrue(ANALYSIS.types)
        for name in ANALYSIS.types:
            self.assertIn(f"\nexport type {name}\n", LIBRARY)
            self.assertNotRegex(INDICATOR, rf"(?m)^type {name}\b")
            self.assertNotRegex(INDICATOR, rf"(?<![.\w]){name}\.new\(")

    def test_library_bodies_reconstruct_canonical_functions_exactly(self):
        canonical_units = {unit.name: unit for unit in split_units(CANONICAL) if unit.kind in ("function", "type")}
        library_units = {unit.name: unit for unit in split_units(LIBRARY.replace("\nexport ", "\n")) if unit.kind in ("function", "type")}
        self.assertEqual(set(library_units), set(ANALYSIS.moved) | set(ANALYSIS.types))
        for name, unit in library_units.items():
            original = "\n".join(canonical_units[name].lines).rstrip("\n")
            text = "\n".join(unit.lines).rstrip("\n")
            if unit.kind == "function":
                extras = ANALYSIS.extra_params[name]
                head, rest = text.split("\n", 1) if "\n" in text else (text, "")
                match = re.match(r"^(\w+)\((.*)\) =>(.*)$", head)
                params = split_top_level_commas(match.group(2))
                injected = params[: len(extras)]
                self.assertEqual([param.split()[-1] for param in injected], extras, name)
                head = f"{name}({', '.join(params[len(extras):])}) =>{match.group(3)}"
                text = head + ("\n" + rest if rest else "")
                text = strip_injections(text, ANALYSIS.extra_params, None)
            self.assertEqual(text, original, f"library copy of {name} differs from canonical")

    def test_indicator_reconstructs_canonical_remainder_exactly(self):
        lines = INDICATOR.split("\n")
        self.assertTrue(lines[1].startswith("// GENERATED") and lines[2].startswith("// Publish"))
        self.assertTrue(lines[3].startswith("indicator(") and lines[4].startswith("import "))
        body = "\n".join([lines[0], lines[3]] + lines[5:])
        restored = strip_injections(body, ANALYSIS.extra_params, LIBRARY_ALIAS)
        expected_units = [
            unit
            for unit in split_units(CANONICAL)
            if unit.kind == "other"
            or (unit.kind == "function" and (unit.name not in ANALYSIS.moved or unit.name in ANALYSIS.duplicated))
        ]
        expected = "\n".join("\n".join(unit.lines) for unit in expected_units)
        self.assertEqual(restored.rstrip("\n"), expected.rstrip("\n"))

    def test_injected_globals_keep_declared_types_and_are_never_read_with_history(self):
        library_units = {unit.name: unit for unit in split_units(LIBRARY.replace("\nexport ", "\n")) if unit.kind == "function"}
        for name in ANALYSIS.moved:
            extras = ANALYSIS.extra_params[name]
            params = split_top_level_commas(library_units[name].params)
            for declared, glob in zip(params, extras):
                self.assertEqual(declared, f"{ANALYSIS.global_types[glob]} {glob}")
            tokens = code_tokens("\n".join(library_units[name].lines[1:]))
            for index, token in enumerate(tokens[:-1]):
                if token in extras and tokens[index + 1] == "[" and (index == 0 or tokens[index - 1] != "."):
                    self.fail(f"{name} reads history of injected global {token}: per-call history would differ")

    def test_functions_reading_global_series_history_stay_in_indicator(self):
        self.assertIn("f_process_double_leg", ANALYSIS.kept)
        self.assertIn("f_analyze_first_leg", ANALYSIS.kept)
        for name in ANALYSIS.kept:
            self.assertRegex(INDICATOR, rf"(?m)^{name}\(")
            self.assertNotRegex(LIBRARY, rf"(?m)^(export )?{name}\(")

    def test_library_never_calls_indicator_functions(self):
        library_tokens = code_tokens(LIBRARY)
        for name in ANALYSIS.kept:
            self.assertNotIn(name, library_tokens)

    def test_compiled_token_proxy_stays_below_tradingview_limit_with_margin(self):
        # Regression proxy only: native TradingView compilation is the authority.
        single_file = len(code_tokens(CANONICAL)) * IL_PER_LEXICAL_TOKEN
        indicator = len(code_tokens(INDICATOR)) * IL_PER_LEXICAL_TOKEN
        library = len(code_tokens(LIBRARY)) * IL_PER_LEXICAL_TOKEN
        self.assertGreater(single_file, TRADINGVIEW_TOKEN_LIMIT)
        self.assertLess(indicator, TRADINGVIEW_TOKEN_LIMIT * 0.85)
        self.assertLess(library, TRADINGVIEW_TOKEN_LIMIT * 0.85)


if __name__ == "__main__":
    unittest.main()
