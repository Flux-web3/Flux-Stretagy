from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


def extract_top_level_function(source: str, signature_prefix: str) -> str:
    lines = source.splitlines()
    start = next(
        (index for index, line in enumerate(lines) if line.startswith(signature_prefix)),
        None,
    )
    if start is None:
        raise AssertionError(f"Missing function signature: {signature_prefix}")

    end = start + 1
    while end < len(lines) and (not lines[end].strip() or lines[end][0].isspace()):
        end += 1
    return "\n".join(lines[start:end]).rstrip()


def transform_library_body(source: str, *, rename_queue_helper: bool = False) -> str:
    """Apply the exact library-boundary renames to Pine code, not strings/comments."""
    output: list[str] = []
    for line in source.splitlines():
        result: list[str] = []
        index = 0
        in_string = False
        escaped = False
        while index < len(line):
            char = line[index]
            if in_string:
                result.append(char)
                index += 1
                if escaped:
                    escaped = False
                elif char == chr(92):
                    escaped = True
                elif char == '"':
                    in_string = False
                continue
            if line.startswith("//", index):
                result.append(line[index:])
                break
            if char == '"':
                in_string = True
                result.append(char)
                index += 1
                continue
            if char.isalpha() or char == "_":
                end = index + 1
                while end < len(line) and (line[end].isalnum() or line[end] == "_"):
                    end += 1
                token = line[index:end]
                if token == "barstate" and line.startswith(".isconfirmed", end):
                    result.append("isConfirmed")
                    index = end + len(".isconfirmed")
                    continue
                if token == "f_add_label" and line.startswith("(", end):
                    result.append(
                        "f_library_add_label(managedLabels, maxLabels, labelSizeChoice, "
                        "pivotColor, bullColor, bearColor, "
                    )
                    index = end + 1
                    continue
                if rename_queue_helper and token == "f_queue_mitigation_target" and line.startswith("(", end):
                    result.append("queueMitigationTarget")
                    index = end
                    continue
                previous = "".join(result[-5:])
                if token == "bar_index" and previous.endswith("xloc."):
                    result.append(token)
                else:
                    result.append({
                        "bar_index": "currentBarIndex",
                        "high": "sourceHigh",
                        "low": "sourceLow",
                        "close": "sourceClose",
                    }.get(token, token))
                index = end
                continue
            result.append(char)
            index += 1
        output.append("".join(result))
    return chr(10).join(output)


class LibraryCandidateParityTests(unittest.TestCase):
    def test_ltf_fvg_candidate_library_matches_canonical_function(self):
        canonical = (ROOT / "pine/liquidity_structure_engine.pine").read_text()
        library = (ROOT / "pine/library_candidate_fvg_core.pine").read_text()

        original_function = extract_top_level_function(
            canonical, "f_process_ltf_fvg_candidates("
        )
        candidate_function = extract_top_level_function(
            library, "export processCandidates("
        )

        expected_candidate = original_function.replace(
            "f_process_ltf_fvg_candidates(",
            "export processCandidates(",
            1,
        )
        self.assertEqual(candidate_function, expected_candidate)

    def test_htf_library_candidate_matches_canonical_types_and_functions(self):
        canonical = (ROOT / "pine/liquidity_structure_engine.pine").read_text()
        library = (ROOT / "pine/library_candidate_htf_core.pine").read_text()

        for original, candidate in (
            ("type HtfBiasResult", "export type HtfBiasResult"),
            ("type HtfContext", "export type HtfContext"),
            ("f_htf_structure_event_mask(", "f_htf_structure_event_mask("),
            ("f_confirmed_htf_context(", "export confirmedContext("),
            ("f_confirmed_htf_bias(", "export confirmedBias("),
        ):
            original_block = extract_top_level_function(canonical, original)
            candidate_block = extract_top_level_function(library, candidate)
            expected = original_block.replace(original, candidate, 1)
            self.assertEqual(candidate_block, expected, candidate)

    def test_htf_library_candidate_declares_both_exported_udts(self):
        library = (ROOT / "pine/library_candidate_htf_core.pine").read_text()
        self.assertIn("export type HtfBiasResult", library)
        self.assertIn("export type HtfContext", library)
        self.assertIn("export confirmedContext(", library)
        self.assertIn("export confirmedBias(", library)

    def test_entry_library_candidate_matches_canonical_helpers(self):
        canonical = (ROOT / "pine/liquidity_structure_engine.pine").read_text()
        library = (ROOT / "pine/library_candidate_entry_core.pine").read_text()

        original_scan = extract_top_level_function(
            canonical, "f_scan_first_leg("
        )
        expected_scan = original_scan.replace(
            "f_scan_first_leg(",
            "export scanFirstLeg(",
            1,
        ).replace(
            "bool drawZones) =>",
            "bool drawZones, color bullZoneColor, color bearZoneColor) =>",
            1,
        ).replace("bullColor", "bullZoneColor").replace(
            "bearColor", "bearZoneColor"
        )
        candidate_scan = extract_top_level_function(
            library, "export scanFirstLeg("
        )
        self.assertEqual(candidate_scan, expected_scan)

        original = extract_top_level_function(canonical, "f_analyze_first_leg(")
        expected = original.replace("f_analyze_first_leg(", "export analyzeFirstLeg(", 1)
        expected = expected.replace("engineAtr14", "atrSeries")
        candidate = extract_top_level_function(library, "export analyzeFirstLeg(")
        self.assertEqual(candidate, expected, "export analyzeFirstLeg")

    def test_entry_library_candidate_has_explicit_export_parameter_types(self):
        library = (ROOT / "pine/library_candidate_entry_core.pine").read_text()
        for signature in (
            "export scanFirstLeg(",
            "export analyzeFirstLeg(",
        ):
            with self.subTest(signature=signature):
                function = extract_top_level_function(library, signature)
                header = function.splitlines()[0]
                parameters = header[header.index("(") + 1:header.rindex(") =>")]
                self.assertTrue(parameters.strip())
                for parameter in parameters.split(","):
                    self.assertRegex(
                        parameter.strip(),
                        r"^(?:(?:simple|series)[ ]+)?(?:int|float|bool|string|color|line|label|box|array<[^>]+>)[ ]+[A-Za-z_][A-Za-z0-9_]*(?:[ ]*=.*)?$",
                    )

    def test_projection_library_candidate_matches_canonical_function(self):
        canonical = (ROOT / "pine/liquidity_structure_engine.pine").read_text()
        library = (ROOT / "pine/library_candidate_projection_core.pine").read_text()
        original = extract_top_level_function(
            canonical, "f_associate_ltf_fvgs("
        )
        expected = original.replace(
            "f_associate_ltf_fvgs(",
            "export associateLtfFvgs(",
            1,
        ).replace(
            "bool sendAlerts) =>",
            "bool sendAlerts, color bullZoneColor, color bearZoneColor) =>",
            1,
        ).replace("bullColor", "bullZoneColor").replace(
            "bearColor", "bearZoneColor"
        )
        candidate = extract_top_level_function(
            library, "export associateLtfFvgs("
        )
        self.assertEqual(candidate, expected)

    def test_state_library_candidate_matches_canonical_helpers(self):
        canonical = (ROOT / "pine/liquidity_structure_engine.pine").read_text()
        library = (ROOT / "pine/library_candidate_state_core.pine").read_text()
        for original_name, candidate_name in (
            ("f_queue_mitigation_target(", "export queueMitigationTarget("),
            ("f_session_containment(", "export sessionContainment("),
            ("f_evict_stale_sequences(", "export evictStaleSequences("),
            ("f_find_protected_liquidity(", "export findProtectedLiquidity("),
        ):
            original = extract_top_level_function(canonical, original_name)
            expected = original.replace(original_name, candidate_name, 1)
            candidate = extract_top_level_function(library, candidate_name)
            self.assertEqual(candidate, expected, candidate_name)

    def test_pending_mitigation_library_candidate_matches_canonical_with_explicit_dependencies(self):
        canonical = (ROOT / "pine/liquidity_structure_engine.pine").read_text()
        library = (ROOT / "pine/library_candidate_state_core.pine").read_text()
        original = extract_top_level_function(canonical, "f_process_pending_mitigation_targets(")
        candidate = extract_top_level_function(library, "export processPendingMitigationTargets(")
        expected_parameters = (
            "int initial_nextMitigationId, bool initial_mitigationBlockCreated, "
            "bool initial_mitigationBlockInvalidated, bool initial_mitigationBlockMitigated, "
            "bool initial_mitigationSourceUnavailable, "
            "array<int> pendingMitigationTargetIds, array<string> pendingMitigationTargetTypes, "
            "array<int> pendingMitigationParentSetupIds, array<int> pendingMitigationBreakBars, "
            "array<int> pendingMitigationRetestBars, array<int> pendingMitigationDirections, "
            "array<int> mitigationPivotTypes, array<int> mitigationPivotBars, "
            "array<float> mitigationPivotTops, array<float> mitigationPivotBottoms, "
            "array<box> mitigationBoxes, array<int> mitigationIds, array<int> mitigationTargetIds, "
            "array<string> mitigationTargetTypes, array<int> mitigationTargetParentSetupIds, "
            "array<int> mitigationDirections, array<float> mitigationTops, array<float> mitigationBottoms, "
            "array<int> mitigationSourcePivotBars, array<int> mitigationCreatedBars, "
            "array<int> mitigationStates, int pivotLength, int maxMitigationOriginScanBars, "
            "string blockBreakRule, color bullColor, color bearColor, bool showMitigationBlocks, "
            "int maxActiveMitigationBlocks, bool showBlockLifecycleLabels, array<label> managedLabels, "
            "int maxLabels, string labelSizeChoice, color pivotColor, series int currentBarIndex, "
            "series bool isConfirmed, series float sourceHigh, series float sourceLow, series float sourceClose"
        )
        self.assertEqual(len(expected_parameters.split(", ")), 43)
        self.assertEqual(candidate.splitlines()[0],
                         f"export processPendingMitigationTargets({expected_parameters}) =>")
        expected_body = transform_library_body(chr(10).join(original.splitlines()[1:]))
        self.assertEqual(candidate, candidate.splitlines()[0] + chr(10) + expected_body)
        for required in (
            "array<int> pendingMitigationTargetIds", "array<int> mitigationPivotTypes",
            "array<box> mitigationBoxes", "array<label> managedLabels",
            "series int currentBarIndex", "series bool isConfirmed",
            "series float sourceHigh", "series float sourceLow", "series float sourceClose",
        ):
            self.assertIn(required, candidate.splitlines()[0])
        for forbidden in ("barstate.isconfirmed", "bar_index", "high[", "low[", "close["):
            self.assertNotIn(forbidden, candidate.replace("xloc.bar_index", ""))

    def test_pending_mitigation_library_label_helpers_preserve_main_label_style_and_retention(self):
        library = (ROOT / "pine/library_candidate_state_core.pine").read_text()
        self.assertIn(
            'choice == "Tiny" ? size.tiny : choice == "Normal" ? size.normal : choice == "Large" ? size.large : size.small',
            library,
        )
        helper = extract_top_level_function(library, "f_library_add_label(")
        self.assertIn("string labelStyle =", helper)
        for expected in (
            "label.style_label_up", "label.style_label_down",
            "color.new(pivotColor, 82)",
            "color.new(isBull ? bullColor : bearColor, 15)",
            "array.push(managedLabels, newLabel)",
            "label.delete(array.shift(managedLabels))",
        ):
            self.assertIn(expected, helper)
        pending = extract_top_level_function(library, "export processPendingMitigationTargets(")
        self.assertEqual(pending.count(
            "f_library_add_label(managedLabels, maxLabels, labelSizeChoice, pivotColor, bullColor, bearColor, "
        ), 4)

    def test_first_leg_entry_ob_library_candidate_matches_canonical_and_reuses_state_core_helpers(self):
        canonical = (ROOT / "pine/liquidity_structure_engine.pine").read_text()
        library = (ROOT / "pine/library_candidate_state_core.pine").read_text()
        original = extract_top_level_function(canonical, "f_process_first_leg_entry_ob_lifecycle(")
        candidate = extract_top_level_function(library, "export processFirstLegEntryObLifecycle(")
        expected_parameters = (
            "bool initial_optionBSupportLiquidityTaken, bool initial_firstLegEntryObExpired, "
            "bool initial_firstLegEntryObInvalidated, bool initial_optionBProtectedExtremeBroken, "
            "bool initial_firstLegEntryObRetested, bool initial_mitigationPendingOverflow, "
            "array<box> firstLegEntryObBoxes, array<int> firstLegEntryObStates, "
            "array<int> firstLegEntryObIds, array<int> firstLegEntryObLegNumbers, "
            "array<float> firstLegEntryObProtectedExtremes, array<int> firstLegEntryObSupportLiquidityIds, "
            "array<bool> firstLegEntryObSupportConsumed, array<string> firstLegEntryObSupportLiquidityKinds, "
            "array<float> firstLegEntryObSupportLiquidityPrices, array<int> firstLegEntryObParentSweepIds, "
            "array<int> firstLegEntryObParentSetupIds, array<int> firstLegEntryObDirections, "
            "array<int> firstLegEntryObCreatedBars, array<int> firstLegEntryObResolutionBars, "
            "array<float> firstLegEntryObTops, array<float> firstLegEntryObBottoms, "
            "array<int> liquidityLevelIds, array<int> liquidityLevelStates, "
            "array<int> pendingMitigationTargetIds, array<string> pendingMitigationTargetTypes, "
            "array<int> pendingMitigationParentSetupIds, array<int> pendingMitigationBreakBars, "
            "array<int> pendingMitigationRetestBars, array<int> pendingMitigationDirections, "
            "bool showDoubleLegs, int maxFirstLegEntryBlockLifeBars, string blockBreakRule, "
            "int maxPendingMitigationTargets, array<label> managedLabels, int maxLabels, "
            "string labelSizeChoice, color pivotColor, color bullColor, color bearColor, "
            "series int currentBarIndex, series bool isConfirmed, series float sourceHigh, "
            "series float sourceLow, series float sourceClose"
        )
        self.assertEqual(len(expected_parameters.split(", ")), 45)
        self.assertEqual(
            candidate.splitlines()[0],
            f"export processFirstLegEntryObLifecycle({expected_parameters}) =>",
        )
        expected_body = transform_library_body(
            chr(10).join(original.splitlines()[1:]), rename_queue_helper=True
        )
        self.assertEqual(candidate, candidate.splitlines()[0] + chr(10) + expected_body)
        self.assertEqual(candidate.count("queueMitigationTarget("), 1)
        self.assertEqual(candidate.count("f_library_add_label("), 5)
        self.assertNotIn("f_queue_mitigation_target(", candidate)
        self.assertNotIn("f_add_label(", candidate)

    def test_library_candidates_are_pine_v6_libraries(self):
        candidates = (
            ("pine/library_candidate_fvg_core.pine", "LiquidityFvgCore"),
            ("pine/library_candidate_htf_core.pine", "LiquidityHtfCore"),
            ("pine/library_candidate_entry_core.pine", "LiquidityEntryCore"),
            ("pine/library_candidate_projection_core.pine", "LiquidityProjectionCore"),
            ("pine/library_candidate_state_core.pine", "LiquidityStateCore"),
        )
        for path, title in candidates:
            with self.subTest(path=path):
                library = (ROOT / path).read_text()
                self.assertTrue(library.startswith("//@version=6\n"))
                self.assertIn(f'library("{title}"', library)


if __name__ == "__main__":
    unittest.main()
