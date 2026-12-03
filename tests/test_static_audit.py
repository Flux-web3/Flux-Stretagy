"""Unit tests for the conservative Pine source static-audit helpers.

These tests validate the audit utility itself; they are not Pine compiler tests.
"""
from __future__ import annotations

import unittest

from scripts.static_audit import (
    check_delimiters,
    count_calls,
    count_first_bar_array_init_blocks,
    count_plot_call_sites,
    count_tuple_fields,
    mask_comments_and_strings,
)


class StaticAuditHelperTests(unittest.TestCase):
    def test_comment_delimiters_are_ignored(self):
        masked, errors = mask_comments_and_strings("value = 1 // ) ] }")
        self.assertEqual(errors, [])
        self.assertEqual(check_delimiters(masked), [])

    def test_string_delimiters_are_ignored(self):
        masked, errors = mask_comments_and_strings('label.new("text ( [ { ) ] }")')
        self.assertEqual(errors, [])
        self.assertEqual(check_delimiters(masked), [])

    def test_escaped_quote_does_not_end_string(self):
        masked, errors = mask_comments_and_strings(r'label.new("say \"hello\"")')
        self.assertEqual(errors, [])
        self.assertEqual(check_delimiters(masked), [])

    def test_unterminated_string_is_reported(self):
        _, errors = mask_comments_and_strings('label.new("unfinished')
        self.assertEqual(len(errors), 1)
        self.assertIn("unterminated", errors[0])

    def test_newline_inside_string_is_reported(self):
        _, errors = mask_comments_and_strings('label.new("first\nsecond")')
        self.assertEqual(len(errors), 1)
        self.assertIn("newline inside string", errors[0])

    def test_unmatched_closing_delimiter_is_reported(self):
        self.assertTrue(check_delimiters("value = 1)"))

    def test_unclosed_opening_delimiter_is_reported(self):
        self.assertTrue(check_delimiters("value = (1 + 2"))

    def test_mismatched_delimiter_types_are_reported(self):
        self.assertTrue(check_delimiters("value = ([)]"))

    def test_plot_call_site_proxy_includes_alertconditions_and_plot_calls(self):
        masked, errors = mask_comments_and_strings(
            'alertcondition(flag, "Name", "Message")\nplot(close)\nbgcolor(color.new(color.red, 80))'
        )
        self.assertEqual(errors, [])
        self.assertEqual(count_plot_call_sites(masked), 3)

    def test_plot_call_site_proxy_ignores_comments_and_string_mentions(self):
        masked, errors = mask_comments_and_strings(
            'alertcondition(flag, "plot(close)", "Message") // plot(high)'
        )
        self.assertEqual(errors, [])
        self.assertEqual(count_plot_call_sites(masked), 1)

    def test_tuple_field_counter_counts_tuples_from_all_request_security_variants(self):
        source = (
            "[a, b, c] = request.security_lower_tf(symbol, tf1, [time, open, close])\n"
            "[d, e] = request.security(symbol, tf2, [time, close])\n"
        )
        masked, errors = mask_comments_and_strings(source)
        self.assertEqual(errors, [])
        self.assertEqual(count_tuple_fields(masked), 5)

    def test_tuple_field_counter_ignores_comments_and_string_mentions_on_separate_lines(self):
        source = (
            '[a, b] = request.security(symbol, tf, [time, close])\n'
            '// [x, y, z] = request.security_lower_tf(symbol, tf, [time, open, close])\n'
            'label.new(" [u, v] = request.security(...) ")\n'
            '[c, d, e] = request.security_lower_tf(symbol, tf2, [time, high, low])\n'
        )
        masked, errors = mask_comments_and_strings(source)
        self.assertEqual(errors, [])
        self.assertEqual(count_tuple_fields(masked), 5)

    def test_call_counter_ignores_comments_and_strings_after_masking(self):
        masked, errors = mask_comments_and_strings(
            'plot(close) // plot(open)\nlabel.new("plot(high)")'
        )
        self.assertEqual(errors, [])
        self.assertEqual(count_calls(masked, r"\bplot\s*\("), 1)


    def test_first_bar_counter_only_counts_array_initialization_blocks(self):
        source = (
            "if barstate.isfirst\\n"
            "    arrayOne := array.new<int>()\\n"
            "if barstate.isfirst\\n"
            "    int ordinaryFirstBarValue = 1\\n"
            "if barstate.islast\\n"
            "    arrayTwo := array.new<int>()\\n"
        )
        masked, errors = mask_comments_and_strings(source)
        self.assertEqual(errors, [])
        self.assertEqual(count_first_bar_array_init_blocks(masked), 1)


if __name__ == "__main__":
    unittest.main()
