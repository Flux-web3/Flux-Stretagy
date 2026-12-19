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

    def test_library_candidates_are_pine_v6_libraries(self):
        candidates = (
            ("pine/library_candidate_fvg_core.pine", "LiquidityFvgCore"),
            ("pine/library_candidate_htf_core.pine", "LiquidityHtfCore"),
        )
        for path, title in candidates:
            with self.subTest(path=path):
                library = (ROOT / path).read_text()
                self.assertTrue(library.startswith("//@version=6\n"))
                self.assertIn(f'library("{title}"', library)


if __name__ == "__main__":
    unittest.main()
