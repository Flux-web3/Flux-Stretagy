#!/usr/bin/env python3
"""Conservative structural checks for the repository's Pine v6 source.

This is not a Pine parser or compiler. It catches selected source-integrity and
resource-budget regressions; TradingView remains the authoritative compiler.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

SOURCE = Path("pine/liquidity_structure_engine.pine")
MAX_REQUEST_CALLS = 40
MAX_ALERTCONDITION_CALLS = 64
MIN_CONFIGURED_BOXES = 390\nMAX_DRAWING_BOXES = 500


def mask_comments_and_strings(source: str) -> tuple[str, list[str]]:
    """Mask // comments and double-quoted strings while preserving newlines."""
    out = list(source)
    errors: list[str] = []
    state = "code"
    escaped = False
    line = 1

    for index, char in enumerate(source):
        if state == "comment":
            if char == "\n":
                state = "code"
            else:
                out[index] = " "
        elif state == "string":
            if char == "\n":
                errors.append(f"newline inside string at line {line}")
                state = "code"
                escaped = False
            else:
                out[index] = " "
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    state = "code"
        else:
            if char == '"':
                out[index] = " "
                state = "string"
            elif char == "/" and index + 1 < len(source) and source[index + 1] == "/":
                out[index] = " "
                state = "comment"
        if char == "\n":
            line += 1

    if state == "string":
        errors.append("unterminated double-quoted string at end of file")
    return "".join(out), errors


def check_delimiters(masked: str) -> list[str]:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[tuple[str, int]] = []
    errors: list[str] = []
    line = 1
    for char in masked:
        if char in "([{":
            stack.append((char, line))
        elif char in ")]}":
            if not stack or stack[-1][0] != pairs[char]:
                errors.append(f"unmatched {char!r} at line {line}")
            else:
                stack.pop()
        if char == "\n":
            line += 1
    errors.extend(f"unclosed {char!r} from line {start}" for char, start in stack)
    return errors


def main() -> int:
    if not SOURCE.is_file():
        print(f"ERROR: missing Pine source: {SOURCE}", file=sys.stderr)
        return 1

    source = SOURCE.read_text(encoding="utf-8")
    errors: list[str] = []
    if not re.search(r"^\s*//@version=6\s*$", source, re.MULTILINE):
        errors.append("Pine v6 version directive not found")

    masked, lexical_errors = mask_comments_and_strings(source)
    errors.extend(lexical_errors)
    errors.extend(check_delimiters(masked))

    security = len(re.findall(r"\brequest\.security\s*\(", masked))
    lower_tf = len(re.findall(r"\brequest\.security_lower_tf\s*\(", masked))
    alertconditions = len(re.findall(r"\balertcondition\s*\(", masked))
    declaration = re.search(r"\bindicator\s*\((.*?)\)", masked, re.DOTALL)
    boxes_match = re.search(r"\bmax_boxes_count\s*=\s*(\d+)", declaration.group(1)) if declaration else None

    if security + lower_tf > MAX_REQUEST_CALLS:
        errors.append(
            f"request call sites ({security + lower_tf}) exceed conservative "
            f"{MAX_REQUEST_CALLS}-call guard"
        )
    if alertconditions > MAX_ALERTCONDITION_CALLS:
        errors.append(
            f"alertcondition call sites ({alertconditions}) exceed "
            f"{MAX_ALERTCONDITION_CALLS}-call guard"
        )
    if not boxes_match:
        errors.append("indicator declaration or max_boxes_count not found")
        boxes = None
    else:
        boxes = int(boxes_match.group(1))
        if boxes < MIN_CONFIGURED_BOXES:
            errors.append(
                f"max_boxes_count ({boxes}) is below the documented {MIN_CONFIGURED_BOXES}-box budget"
            )
        if boxes > MAX_DRAWING_BOXES:
            errors.append(
                f"max_boxes_count ({boxes}) exceeds {MAX_DRAWING_BOXES}"
            )

    print("Pine source static audit (not a compiler)")
    print(f"  Source lines: {len(source.splitlines())}")
    print(f"  request.security call sites: {security}")
    print(f"  request.security_lower_tf call sites: {lower_tf}")
    print(f"  Combined request call sites: {security + lower_tf}")
    print(f"  alertcondition call sites: {alertconditions}")
    print(f"  max_boxes_count: {boxes if boxes is not None else 'not detected'}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("PASS: selected lexical, delimiter and resource guards are satisfied.")
    print("LIMIT: this does not establish Pine compiler or TradingView runtime correctness.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
