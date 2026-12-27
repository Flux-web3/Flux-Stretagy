"""Contract tests for the TradingView indicator + core library split (CE10117 remedy).

TradingView rejected the single-file script with CE10117 (127,953 compiled tokens against
100,256). Imported library code does not count toward the importing script's limit, so the
TradingView deliverable is generated as an indicator plus a library. These tests prove the split
is a purely syntactic, behaviour-preserving transform of the canonical source. They do not
compile Pine: native TradingView compilation remains the release gate.
"""
from __future__ import annotations

import contextlib
import io
import re
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

from scripts import build_tradingview_split as generator
from scripts.build_tradingview_split import (
    FALLBACK,
    INDICATOR_OUTPUT,
    LIBRARY_ALIAS,
    LIBRARY_NAME,
    LIBRARY_OUTPUT,
    PRIMARY,
    SOURCE,
    USERNAME_PLACEHOLDER,
    VARIANTS,
    analyse,
    build,
    code_tokens,
    expected_outputs,
    lex,
    split_top_level_commas,
    split_units,
    stale_outputs,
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
                    self.fail(f"{name} reads history of injected global {token}: only consistent if the call runs every bar")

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


def reconstruct_canonical(indicator: str, library: str, variant) -> str:
    """Rebuild the canonical file from a generated pair, using only the pair and the unit order."""
    analysis = analyse(CANONICAL, variant.keep)
    lines = indicator.split("\n")
    if variant.marker:
        assert lines.pop(5) == f"int fallbackBuildMarker = {LIBRARY_ALIAS}.{variant.marker}({variant.library_version})"
        marker_export = f"export {variant.marker}(int build) => build\n\n"
        assert library.count(marker_export) == 1
        library = library.replace(marker_export, "")
    declaration = lines[3].replace(f'{variant.shorttitle_suffix}"', '"', 1) if variant.shorttitle_suffix else lines[3]
    body = strip_injections("\n".join([lines[0], declaration] + lines[5:]), analysis.extra_params, LIBRARY_ALIAS)
    resident = iter(split_units(body))
    moved = {}
    for unit in split_units(library.replace("\nexport ", "\n")):
        if unit.kind == "type":
            moved[unit.name] = "\n".join(unit.lines)
        elif unit.kind == "function":
            extras = analysis.extra_params[unit.name]
            text = "\n".join(unit.lines)
            head, newline, rest = text.partition("\n")
            match = re.match(r"^(\w+)\((.*)\) =>(.*)$", head)
            params = split_top_level_commas(match.group(2))[len(extras):]
            text = f"{match.group(1)}({', '.join(params)}) =>{match.group(3)}{newline}{rest}"
            moved[unit.name] = strip_injections(text, analysis.extra_params, None)
    parts = []
    for unit in analysis.units:
        if unit.name in moved and unit.name not in analysis.duplicated:
            parts.append(moved[unit.name])
            continue
        parts.append("\n".join(next(resident).lines))
        if unit.name in analysis.duplicated and moved[unit.name].rstrip("\n") != parts[-1].rstrip("\n"):
            parts.append(moved[unit.name])  # the two copies differ: keep both so the comparison fails
    assert next(resident, None) is None, "indicator contains code that is not canonical"
    text = "\n".join(parts)
    # The generator ends every file with a newline; the canonical file currently has none.
    if not CANONICAL.endswith("\n"):
        assert text.endswith("\n")
        text = text[:-1]
    return text


def library_calls(indicator: str) -> dict[str, list[int]]:
    """Argument counts of every core.name(...) call in the indicator."""
    tokens = code_tokens(indicator)
    calls: dict[str, list[int]] = {}
    for index in range(len(tokens) - 3):
        if tokens[index] != LIBRARY_ALIAS or tokens[index + 1] != "." or tokens[index + 3] != "(":
            continue
        depth, count, cursor = 1, 0, index + 4
        if tokens[cursor] != ")":
            count = 1
        while depth:
            token = tokens[cursor]
            depth += (token in "([") - (token in ")]")
            count += token == "," and depth == 1
            cursor += 1
        calls.setdefault(tokens[index + 2], []).append(count)
    return calls


def exported_functions(library: str) -> dict[str, int]:
    exports = re.findall(r"(?m)^export (\w+)\((.*)\) =>", library)
    return {name: len(split_top_level_commas(params)) for name, params in exports}


class TradingViewVariantTests(unittest.TestCase):
    """Primary (library v1) and fallback (library v2) must be reproducible and not interchangeable."""

    @classmethod
    def setUpClass(cls):
        cls.pairs = {variant.name: build(CANONICAL, variant)[:2] for variant in VARIANTS}

    def test_both_variants_are_deterministic_and_match_committed_files(self):
        for variant in VARIANTS:
            with self.subTest(variant.name):
                self.assertEqual(build(CANONICAL, variant)[:2], self.pairs[variant.name])
                indicator, library = self.pairs[variant.name]
                self.assertEqual(variant.indicator_output.read_text(encoding="utf-8"), indicator)
                self.assertEqual(variant.library_output.read_text(encoding="utf-8"), library)

    def test_both_variants_reconstruct_the_canonical_source_byte_for_byte(self):
        for variant in VARIANTS:
            with self.subTest(variant.name):
                self.assertEqual(reconstruct_canonical(*self.pairs[variant.name], variant), CANONICAL)

    def test_reconstruction_detects_a_changed_library_or_indicator(self):
        for variant in VARIANTS:
            indicator, library = self.pairs[variant.name]
            changed = library.replace("array.size(", "array.sizes(", 1)
            self.assertNotEqual(reconstruct_canonical(indicator, changed, variant), CANONICAL)
            changed = indicator.replace("alertcondition(", "alertconditions(", 1)
            self.assertNotEqual(reconstruct_canonical(changed, library, variant), CANONICAL)

    def test_versions_and_file_names_are_distinct(self):
        self.assertEqual((PRIMARY.library_version, FALLBACK.library_version), (1, 2))
        outputs = [path for variant in VARIANTS for path in (variant.indicator_output, variant.library_output)]
        self.assertEqual(len(set(outputs)), 4)
        for variant in VARIANTS:
            indicator, library = self.pairs[variant.name]
            imports = [line for line in indicator.split("\n") if line.startswith("import ")]
            self.assertEqual(imports, [f"import {USERNAME_PLACEHOLDER}/{LIBRARY_NAME}/{variant.library_version} as {LIBRARY_ALIAS}"])
            self.assertIn(f"pine/{variant.library_output.name} ", indicator)
            self.assertIn(f"pine/{variant.indicator_output.name};", library)
            self.assertIn(f'\nlibrary("{LIBRARY_NAME}", overlay=true)\n', library)

    def test_fallback_is_labelled_and_primary_is_not(self):
        for text in self.pairs["fallback"]:
            self.assertIn("FALLBACK BUILD, library version 2", text)
        for text in self.pairs["primary"]:
            self.assertNotIn("FALLBACK", text)
            self.assertNotIn(FALLBACK.marker, text)
        self.assertIn('shorttitle="LMS Engine FALLBACK"', self.pairs["fallback"][0])

    def test_a_mismatched_indicator_and_library_cannot_link(self):
        for variant in VARIANTS:
            for other in VARIANTS:
                calls = set(library_calls(self.pairs[variant.name][0])) - set(re.findall(r"(?m)^export type (\w+)", self.pairs[other.name][1]))
                missing = calls - set(exported_functions(self.pairs[other.name][1]))
                if variant is other:
                    self.assertEqual(missing, set())
                else:
                    self.assertTrue(missing, f"{variant.name} indicator would silently accept the {other.name} library")
        self.assertIn("f_emit_double_leg_setup", library_calls(self.pairs["primary"][0]))
        self.assertIn(FALLBACK.marker, library_calls(self.pairs["fallback"][0]))

    def test_fallback_keeps_every_dynamic_built_in_history_reader(self):
        """R1: list the library functions that read x[expression], derived from the source."""
        def dynamic_readers(analysis):
            found = set()
            for name in analysis.moved:
                for line in analysis.functions[name].lines:
                    code = "".join(value for kind, value, _, _ in lex(line) if kind not in ("comment", "string"))
                    if re.search(r"\b(?:open|high|low|close|time|time_close|bar_index)\[\s*(?!\d+\s*\])", code):
                        found.add(name)
            return found

        self.assertEqual(dynamic_readers(analyse(CANONICAL)), set(FALLBACK.keep))
        self.assertEqual(dynamic_readers(analyse(CANONICAL, FALLBACK.keep)), set())

    def test_unknown_keep_name_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "f_missing"):
            build(CANONICAL, replace(FALLBACK, keep=("f_missing",)))

    def _in_temporary_directory(self, directory):
        variants = tuple(
            replace(variant, indicator_output=Path(directory) / variant.indicator_output.name, library_output=Path(directory) / variant.library_output.name)
            for variant in VARIANTS
        )
        outputs = {
            Path(directory) / path.name: text for path, text in expected_outputs(CANONICAL).items()
        }
        return variants, outputs

    def test_stale_missing_swapped_and_personalised_outputs_are_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            _, outputs = self._in_temporary_directory(directory)
            for path, text in outputs.items():
                path.write_text(text, encoding="utf-8")
            self.assertEqual(stale_outputs(outputs), [])
            primary, fallback = (Path(directory) / variant.library_output.name for variant in VARIANTS)
            primary.write_text(outputs[fallback], encoding="utf-8")
            self.assertEqual(stale_outputs(outputs), [f"{primary.name} contains the generated text of {fallback.name}"])
            primary.unlink()
            self.assertEqual(stale_outputs(outputs), [f"{primary.name} is missing"])
            primary.write_text(outputs[primary], encoding="utf-8")
            indicator = Path(directory) / FALLBACK.indicator_output.name
            for edited in (
                outputs[indicator].replace(USERNAME_PLACEHOLDER, "someone"),
                outputs[indicator].replace(f"/{LIBRARY_NAME}/2 ", f"/{LIBRARY_NAME}/1 "),
            ):
                indicator.write_text(edited, encoding="utf-8")
                self.assertEqual(stale_outputs(outputs), [f"{indicator.name} is stale"])

    def test_command_line_check_and_write_modes(self):
        with tempfile.TemporaryDirectory() as directory:
            variants, _ = self._in_temporary_directory(directory)
            run = lambda *arguments: generator.main(list(arguments))
            with mock.patch.object(generator, "VARIANTS", variants), mock.patch.object(generator, "ROOT", Path(directory)), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(run("--check"), 1)
                # A single variant writes its own two files only.
                self.assertEqual(run("--variant", "fallback", "--write"), 0)
                self.assertEqual({path.name for path in Path(directory).iterdir()}, {FALLBACK.indicator_output.name, FALLBACK.library_output.name})
                self.assertEqual(run("--variant", "fallback", "--check"), 0)
                self.assertEqual(run("--variant", "primary", "--check"), 1)


class EquivalenceCoverageTests(unittest.TestCase):
    def test_ci_runs_every_build_and_scenario_without_masking_failures(self):
        workflow = (SOURCE.parents[1] / ".github/workflows/reference-validation.yml").read_text(encoding="utf-8")
        commands = re.findall(r"(?m)^        run: (.*)$", workflow)
        script = "node tests/tradingview_split_equivalence.mjs"
        for command in (
            script, f"{script} fallback",
            *(f"{script.replace('node', 'node --expose-gc --max-old-space-size=3072', 1)} {variant.name} {scenario}" for variant in VARIANTS for scenario in ("scanner", "scanner-paths")),
            "node tests/pinets_runtime_smoke.mjs",
            "python scripts/static_audit.py",
            "python scripts/build_vela_compact.py --check",
            "python -m unittest discover -s tests -v",
        ):
            self.assertEqual(commands.count(command), 1, command)
        for masking in ("continue-on-error", "||", "set +e", "if:"):
            self.assertNotIn(masking, workflow)

    def test_scanner_only_runs_on_confirmed_chart_bars(self):
        # Realtime intrabar behaviour itself can only be observed on TradingView.
        body = [line for line in ANALYSIS.functions["f_process_entry_scanner"].lines[1:] if line.strip()]
        self.assertTrue(body[0].startswith("    if barstate.isconfirmed and scannerValid"))
        outside = [line for line in body[1:] if re.match(r"    \S", line)]
        self.assertEqual(outside, ["    scannerState.fSequence"])


class TradingViewBoundaryTests(unittest.TestCase):
    """Static evidence for audit risks R3 and R4. None of this proves TradingView accepts the code."""

    def test_every_library_call_passes_the_declared_number_of_arguments(self):
        for variant in VARIANTS:
            indicator, library, _ = build(CANONICAL, variant)
            exports = exported_functions(library)
            checked = 0
            for name, counts in library_calls(indicator).items():
                if name in exports:
                    self.assertEqual(set(counts), {exports[name]}, f"{variant.name}: {name}")
                    checked += len(counts)
            self.assertGreater(checked, 20)

    def test_largest_library_signature_is_recorded(self):
        # R3: no parameter-count limit is documented. This pins the size the owner must compile.
        exports = exported_functions(build(CANONICAL, PRIMARY)[1])
        self.assertEqual(max(exports.items(), key=lambda item: item[1]), ("f_emit_double_leg_setup", 106))
        fallback = exported_functions(build(CANONICAL, FALLBACK)[1])
        self.assertLess(max(fallback.values()), 106)

    def test_requested_library_types_have_only_fundamental_fields(self):
        # R4: Pine documents that request.security() can return objects whose fields are fundamental
        # types. It does not document imported functions or types in that position.
        for variant, functions in ((PRIMARY, {"f_confirmed_htf_bias": 3, "f_confirmed_htf_context": 3}), (FALLBACK, {"f_confirmed_htf_bias": 3})):
            indicator, library, _ = build(CANONICAL, variant)
            requests = re.findall(r"(?m)^(.*)= request\.security\(.*?(core\.)?(f_confirmed_htf_\w+)\(", indicator)
            self.assertEqual(len(requests), 6)
            imported = [name for _, alias, name in requests if alias]
            self.assertEqual({name: imported.count(name) for name in set(imported)}, functions)
            for declaration, _, _ in requests:
                type_name = re.search(r"core\.(\w+) \w+ $", declaration).group(1)
                fields = re.search(rf"(?m)^export type {type_name}\n((?:    .*\n)+)", library).group(1)
                for line in fields.splitlines():
                    if line.strip() and not line.strip().startswith("//"):
                        self.assertRegex(line, r"^    (int|float|bool|string|color) \w+", type_name)


if __name__ == "__main__":
    unittest.main()
