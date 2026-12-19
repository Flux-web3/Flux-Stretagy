"""Regression guard for TradingView CW10026 inline-input title warnings."""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import re
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"


def _skip_string_or_comment(source: str, index: int) -> int:
    """Return the first character after a Pine string or // comment."""
    if source.startswith("//", index):
        newline = source.find("\n", index)
        return len(source) if newline < 0 else newline + 1
    if source[index] != '"':
        return index
    index += 1
    escaped = False
    while index < len(source):
        char = source[index]
        index += 1
        if escaped:
            escaped = False
        elif char == chr(92):
            escaped = True
        elif char == '"':
            break
    return index


def _split_call_arguments(arguments: str) -> list[str]:
    parts: list[str] = []
    current: list[str] = []
    depth = 0
    index = 0
    while index < len(arguments):
        char = arguments[index]
        if char == '"':
            end = _skip_string_or_comment(arguments, index)
            current.append(arguments[index:end])
            index = end
            continue
        if arguments.startswith("//", index):
            end = _skip_string_or_comment(arguments, index)
            current.append(arguments[index:end])
            index = end
            continue
        if char in "([{":
            depth += 1
        elif char in ")]}":
            depth -= 1
        if char == "," and depth == 0:
            parts.append("".join(current).strip())
            current = []
        else:
            current.append(char)
        index += 1
    if "".join(current).strip():
        parts.append("".join(current).strip())
    return parts


def _find_input_calls(source: str) -> list[str]:
    calls: list[str] = []
    index = 0
    while index < len(source):
        if source[index] == '"' or source.startswith("//", index):
            index = _skip_string_or_comment(source, index)
            continue
        if source.startswith("input.", index):
            before = source[index - 1] if index else " "
            after_prefix = index + len("input.")
            if not (before.isalnum() or before == "_"):
                name_end = after_prefix
                while name_end < len(source) and (
                    source[name_end].isalnum() or source[name_end] == "_"
                ):
                    name_end += 1
                cursor = name_end
                while cursor < len(source) and source[cursor].isspace():
                    cursor += 1
                if cursor < len(source) and source[cursor] == "(":
                    depth = 1
                    end = cursor + 1
                    while end < len(source) and depth:
                        if source[end] == '"' or source.startswith("//", end):
                            end = _skip_string_or_comment(source, end)
                            continue
                        if source[end] == "(":
                            depth += 1
                        elif source[end] == ")":
                            depth -= 1
                        end += 1
                    if depth == 0:
                        calls.append(source[cursor + 1:end - 1])
                        index = end
                        continue
        index += 1
    return calls


def _inline_title(call_arguments: str) -> tuple[str | None, str | None]:
    parts = _split_call_arguments(call_arguments)
    inline_value: str | None = None
    title_value: str | None = parts[1] if len(parts) > 1 else None
    for part in parts:
        inline_match = re.match(r"inline\s*=\s*(.+)$", part, re.DOTALL)
        if inline_match:
            inline_value = inline_match.group(1).strip()
        title_match = re.match(r"title\s*=\s*(.+)$", part, re.DOTALL)
        if title_match:
            title_value = title_match.group(1).strip()
    if inline_value and len(inline_value) >= 2 and inline_value[0] == inline_value[-1] == '"':
        inline_value = inline_value[1:-1]
    if title_value and title_value.strip() == '""':
        title_value = ""
    return inline_value, title_value


class InlineInputAlignmentTests(unittest.TestCase):
    def test_every_secondary_inline_input_has_an_empty_title(self):
        source = SOURCE.read_text(encoding="utf-8")
        groups: dict[str, list[tuple[int, str | None]]] = defaultdict(list)
        calls = _find_input_calls(source)
        self.assertGreaterEqual(len(calls), 40, "Input-call parser did not find enough declarations.")

        for call in calls:
            inline, title = _inline_title(call)
            if inline:
                groups[inline].append((len(groups[inline]), title))

        self.assertGreaterEqual(len(groups), 20, "Input-call parser did not identify inline groups.")
        violations = {
            name: members[1:]
            for name, members in groups.items()
            if any(title not in (None, "") for _, title in members[1:])
        }
        self.assertEqual(
            violations,
            {},
            "CW10026: secondary inputs in an inline group must use an empty title.",
        )


if __name__ == "__main__":
    unittest.main()
