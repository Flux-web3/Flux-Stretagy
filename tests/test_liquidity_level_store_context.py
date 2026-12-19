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
            r"type LiquidityLevelStore\n(?P<body>(?:    .*\n)+)", self.source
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

    def test_all_26_call_sites_use_the_same_context_after_session_deduplication(self):
        lines = self.source.splitlines()
        calls = [
            line for line in lines
            if "f_store_liquidity_level(" in line
            and not line.startswith("f_store_liquidity_level(")
        ]
        self.assertEqual(len(calls), 26)
        self.assertTrue(all("f_store_liquidity_level(liquidityLevelStore," in line
                            for line in calls))
        self.assertNotIn("f_store_liquidity_level(liquidityLines,", self.source)

        # The four session-specific call groups have been consolidated into
        # one processor that owns exactly one Open, one High and one Low call.
        helper = self.source.split("f_process_session_liquidity_slot(", 1)[1].split(
            "\\nf_process_session_liquidity(", 1
        )[0]
        session_store_calls = [
            line for line in helper.splitlines()
            if "f_store_liquidity_level(" in line
        ]
        self.assertEqual(len(session_store_calls), 3)
        self.assertTrue(all("f_store_liquidity_level(liquidityLevelStore," in line
                            for line in session_store_calls))


    def test_ltf_projection_contexts_preserve_all_parallel_arrays(self):
        expected = {
            "LtfFvgCandidateStore": [
                "array<int> directions", "array<float> tops", "array<float> bottoms",
                "array<float> midpoints", "array<int> startTimes",
                "array<int> confirmedTimes", "array<bool> mitigated",
            ],
            "LtfProjectedFvgStore": [
                "array<box> boxes", "array<int> ids", "array<int> slots",
                "array<string> timeframes", "array<int> directions",
                "array<float> tops", "array<float> bottoms", "array<float> midpoints",
                "array<int> parentIds", "array<int> sourceStartTimes",
                "array<int> sourceConfirmedTimes", "array<int> createdBars",
                "array<int> nextId",
            ],
        }
        for type_name, fields in expected.items():
            match = re.search(
                rf"type {type_name}\n(?P<body>(?:    .*\n)+)", self.source
            )
            self.assertIsNotNone(match, type_name)
            for field in fields:
                self.assertIn(field, match.group("body"))

    def test_ltf_projection_contexts_wrap_existing_arrays(self):
        expected = [
            "ltf1CandidateStore := LtfFvgCandidateStore.new(ltf1CandidateDirections, ltf1CandidateTops, ltf1CandidateBottoms, ltf1CandidateMidpoints, ltf1CandidateStartTimes, ltf1CandidateConfirmedTimes, ltf1CandidateMitigated)",
            "ltf2CandidateStore := LtfFvgCandidateStore.new(ltf2CandidateDirections, ltf2CandidateTops, ltf2CandidateBottoms, ltf2CandidateMidpoints, ltf2CandidateStartTimes, ltf2CandidateConfirmedTimes, ltf2CandidateMitigated)",
            "ltf3CandidateStore := LtfFvgCandidateStore.new(ltf3CandidateDirections, ltf3CandidateTops, ltf3CandidateBottoms, ltf3CandidateMidpoints, ltf3CandidateStartTimes, ltf3CandidateConfirmedTimes, ltf3CandidateMitigated)",
            "ltfProjectedFvgStore := LtfProjectedFvgStore.new(ltfProjectedFvgBoxes, ltfProjectedFvgIds, ltfProjectedFvgSlots, ltfProjectedFvgTimeframes, ltfProjectedFvgDirections, ltfProjectedFvgTops, ltfProjectedFvgBottoms, ltfProjectedFvgMidpoints, ltfProjectedFvgParentSetupIds, ltfProjectedFvgSourceStartTimes, ltfProjectedFvgSourceConfirmedTimes, ltfProjectedFvgCreatedBars, nextLtfProjectedZoneId)",
        ]
        for line in expected:
            self.assertIn(line, self.source)

    def test_ltf_projection_helper_and_all_six_calls_use_contexts(self):
        signature = (
            "f_associate_ltf_fvgs(LtfFvgCandidateStore candidates, int slot, "
            "string sourceTimeframe, int parentDirection, int parentSetupId, "
            "int parentLegNumber, int legStartTime, int legEndTime, bool visible, "
            "LtfProjectedFvgStore projected, int maxZones, bool sendAlerts) =>"
        )
        self.assertIn(signature, self.source)
        self.assertIn("candidates.directions", self.source)
        self.assertIn("projected.boxes", self.source)
        calls = [
            line for line in self.source.splitlines()
            if "f_associate_ltf_fvgs(" in line
            and not line.startswith("f_associate_ltf_fvgs(")
        ]
        self.assertEqual(len(calls), 3)  # One call per slot; direction is a helper argument.
        self.assertTrue(all("ltfProjectedFvgStore" in line for line in calls))
        self.assertTrue(all("CandidateStore" in line for line in calls))
        self.assertNotIn("f_associate_ltf_fvgs(ltf1CandidateDirections", self.source)



    def test_breaker_and_htf_fvg_contexts_preserve_all_parallel_arrays(self):
        expected = {
            "BreakerStore": [
                "array<box> boxes", "array<int> ids", "array<float> tops",
                "array<float> bottoms", "array<int> origins", "array<int> states",
                "array<int> createdBars", "array<int> stateBars", "array<int> breakBars",
                "array<float> postHighs", "array<float> postLows", "array<bool> fallbacks",
            ],
            "HtfFvgStore": [
                "array<box> boxes", "array<int> ids", "array<int> slots",
                "array<int> directions", "array<float> tops", "array<float> bottoms",
                "array<float> mids", "array<int> createdBars",
                "array<int> sourceCreatedTimes",
            ],
        }
        for type_name, fields in expected.items():
            match = re.search(
                rf"type {type_name}\n(?P<body>(?:    .*\n)+)", self.source
            )
            self.assertIsNotNone(match, type_name)
            for field in fields:
                self.assertIn(field, match.group("body"))

    def test_breaker_and_htf_fvg_contexts_wrap_existing_arrays(self):
        self.assertIn(
            "breakerStore := BreakerStore.new(breakerBoxes, breakerIds, breakerTops, breakerBottoms, breakerOrigins, breakerStates, breakerCreatedBars, breakerStateBars, breakerBreakBars, breakerPostHighs, breakerPostLows, breakerFallbacks)",
            self.source,
        )
        self.assertIn(
            "htfFvgStore := HtfFvgStore.new(htfFvgBoxes, htfFvgIds, htfFvgSlots, htfFvgDirections, htfFvgTops, htfFvgBottoms, htfFvgMidpoints, htfFvgCreatedBars, htfFvgSourceCreatedTimes)",
            self.source,
        )

    def test_breaker_and_htf_fvg_helpers_use_contexts_at_all_call_sites(self):
        self.assertIn(
            "f_store_breaker(BreakerStore store, int leftBar, float top, float bottom, int direction, bool fallback, bool visible, int maxCount, int blockId) =>",
            self.source,
        )
        self.assertIn(
            "f_store_htf_fvg(HtfFvgStore store, int zoneId, int slot, int direction, float top, float bottom, int leftTime, int sourceCreatedTime, int hostTime, bool visible, int maxCount) =>",
            self.source,
        )
        breaker_calls = [
            line for line in self.source.splitlines()
            if "f_store_breaker(" in line and not line.startswith("f_store_breaker(")
        ]
        htf_calls = [
            line for line in self.source.splitlines()
            if "f_store_htf_fvg(" in line and not line.startswith("f_store_htf_fvg(")
        ]
        self.assertEqual(len(breaker_calls), 4)
        self.assertEqual(len(htf_calls), 1)
        self.assertEqual(self.source.count("f_process_htf_fvg_source_event("), 4)
        self.assertTrue(all("f_store_breaker(breakerStore," in line for line in breaker_calls))
        self.assertTrue(all("f_store_htf_fvg(store," in line for line in htf_calls))



if __name__ == "__main__":
    unittest.main()
