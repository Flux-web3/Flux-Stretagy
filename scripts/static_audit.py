#!/usr/bin/env python3
"""Conservative source-integrity and resource guards for the Pine v6 indicator.

This is deliberately not a Pine parser or compiler. TradingView's Pine Editor
remains the authoritative compiler and runtime.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

SOURCE = Path("pine/liquidity_structure_engine.pine")
MAX_REQUEST_CALL_SITES = 40  # Conservative call-site guard; Pine limits unique request contexts.
MAX_REQUEST_TUPLE_ELEMENTS = 127
EXPECTED_SECURITY_CALL_SITES = 14  # 8 scalar + 3 HTF bias UDT + 3 HTF context UDT requests.
EXPECTED_LOWER_TF_CALL_SITES = 6  # 3 independent entry scans + 3 LTF FVG projections.
EXPECTED_LOWER_TF_TUPLE_ELEMENTS = 39  # 3 * 6 entry fields + 3 * 7 projection fields.
EXPECTED_HTF_BIAS_REQUESTS = 3
EXPECTED_HTF_CONTEXT_REQUESTS = 3
EXPECTED_ENTRY_LTF_REQUESTS = 3
EXPECTED_PROJECTION_LTF_REQUESTS = 3
EXPECTED_ENTRY_SCANNER_STATES = 3
EXPECTED_ENTRY_SCANNER_CALLS = 3  # One shared processor call per isolated state.
EXPECTED_ALERTCONDITION_CALL_SITES = 64
EXPECTED_DYNAMIC_ALERT_CALL_SITES = 5  # Bull/bear countertrend alerts share one directional emitter.
EXPECTED_PERSISTENT_ARRAYS = 161
EXPECTED_FIRST_BAR_ARRAY_INIT_BLOCKS = 4
EXPECTED_LAZY_SCANNER_STATES = 3
MAX_PLOT_CALL_SITES = 64
MAX_DRAWING_OBJECTS = 500
MIN_CONFIGURED_BOXES = 390  # Must cover the documented worst-case feature budget.
MIN_CONFIGURED_LINES = 260  # 200 liquidity references + 15 four-line LTF plans.


def mask_comments_and_strings(source: str) -> tuple[str, list[str]]:
    """Mask // comments and double-quoted strings while preserving newlines."""
    output = list(source)
    errors: list[str] = []
    state = "code"
    escaped = False
    string_newline_reported = False
    line = 1

    for index, char in enumerate(source):
        if state == "comment":
            if char == "\n":
                state = "code"
            else:
                output[index] = " "
        elif state == "string":
            if char == "\n":
                if not string_newline_reported:
                    errors.append(f"newline inside string at line {line}")
                    string_newline_reported = True
                escaped = False
            else:
                output[index] = " "
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    state = "code"
                    string_newline_reported = False
        else:
            if char == '"':
                output[index] = " "
                state = "string"
                string_newline_reported = False
            elif char == "/" and index + 1 < len(source) and source[index + 1] == "/":
                output[index] = " "
                state = "comment"
        if char == "\n":
            line += 1

    if state == "string":
        errors.append("unterminated double-quoted string at end of file")
    return "".join(output), errors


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


def count_calls(masked: str, pattern: str) -> int:
    return len(re.findall(pattern, masked))


PLOT_CALL_PATTERN = (
    r"\b(?:plot|plotshape|plotchar|plotarrow|plotcandle|plotbar|bgcolor|barcolor|fill|hline)\s*\("
)


def count_plot_call_sites(masked: str) -> int:
    """Count plot-producing call sites as a regression proxy, not exact Pine plot usage."""
    alertconditions = count_calls(masked, r"\balertcondition\s*\(")
    plot_calls = count_calls(masked, PLOT_CALL_PATTERN)
    return alertconditions + plot_calls


def count_tuple_fields(masked: str) -> int:
    """Count explicit tuple bindings returned by any request.security* call."""
    matches = re.findall(
        r"\[([^\]\n]+)\]\s*=\s*request\.(?:security|security_lower_tf)\s*\(",
        masked,
    )
    return sum(len([field for field in item.split(",") if field.strip()]) for item in matches)


def count_first_bar_array_init_blocks(masked: str) -> int:
    """Count first-bar blocks that actually allocate one or more persistent arrays."""
    lines = masked.splitlines()
    total = 0
    for index, line in enumerate(lines):
        match = re.match(r"^(\s*)if\s+barstate\.isfirst\s*$", line)
        if not match:
            continue
        parent_indent = len(match.group(1))
        for child in lines[index + 1:]:
            if child.strip() and len(child) - len(child.lstrip()) <= parent_indent:
                break
            if re.match(r"^\s*[A-Za-z_]\w*\s*:=\s*array\.new<", child):
                total += 1
                break
    return total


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

    security = count_calls(masked, r"\brequest\.security\s*\(")
    lower_tf = count_calls(masked, r"\brequest\.security_lower_tf\s*\(")
    request_sites = security + lower_tf
    tuple_elements = count_tuple_fields(masked)
    htf_bias_requests = count_calls(masked, r"\bHtfBiasResult\s+htfBiasData\d\s*=\s*request\.security\s*\(")
    htf_context_requests = count_calls(masked, r"\bHtfContext\s+htf\dRaw\s*=\s*request\.security\s*\(")
    entry_ltf_requests = count_calls(masked, r"request\.security_lower_tf\s*\(\s*syminfo\.tickerid\s*,\s*entrySlot\d")
    projection_ltf_requests = count_calls(masked, r"request\.security_lower_tf\s*\(\s*syminfo\.tickerid\s*,\s*ltf\dProjectionRequestTimeframe")
    alertconditions = count_calls(masked, r"\balertcondition\s*\(")
    dynamic_alerts = count_calls(masked, r"\balert\s*\(")
    while_loops = count_calls(masked, r"\bwhile\s+")
    persistent_array_declarations = re.findall(
        r"^\s*var\s+array<([^>]+)>\s+([A-Za-z_]\w*)\s*=\s*na\b",
        masked,
        re.MULTILINE,
    )
    persistent_array_initializers = re.findall(
        r"^\s*([A-Za-z_]\w*)\s*:=\s*array\.new<([^>]+)>\s*\(",
        masked,
        re.MULTILINE,
    )
    declared_arrays = {name: element_type for element_type, name in persistent_array_declarations}
    initialized_arrays = {name: element_type for name, element_type in persistent_array_initializers}
    first_bar_array_init_blocks = count_first_bar_array_init_blocks(masked)
    lazy_scanner_states = count_calls(masked, r"\bvar\s+LtfEntryScanner\s+entryScanner[1-3]\s*=\s*na")
    initialized_scanner_states = count_calls(masked, r"\bentryScanner[1-3]\s*:=\s*LtfEntryScanner\.new\s*\(")
    entry_timestamp_casts = count_calls(masked, r"request\.security_lower_tf\s*\(\s*syminfo\.tickerid\s*,\s*entrySlot[1-3]RequestTimeframe\s*,\s*\[\s*int\(time\)")
    projection_timestamp_casts = count_calls(masked, r"request\.security_lower_tf\s*\(\s*syminfo\.tickerid\s*,\s*ltf[1-3]ProjectionRequestTimeframe\s*,\s*\[\s*int\(time\)\s*,\s*int\(time_close\)")
    htf_bias_request_lines = re.findall(
        r"^(HtfBiasResult\s+htfBiasData[1-3]\s*=\s*request\.security\s*\()",
        masked,
        re.MULTILINE,
    )
    entry_scanner_states = count_calls(masked, r"\bvar\s+LtfEntryScanner\s+entryScanner[1-3]\s*=",)
    entry_scanner_calls = count_calls(masked, r"\bf_process_entry_scanner\s*\(\s*entryScanner[1-3]\b")
    legacy_slot_four_or_five = re.search(
        r"\b(?:htf[45]\w*|htfBias[45]\w*|"
        r"entryLowerTimeframe[45]|enableEntryLtf[45]|entrySlot[45]\w*|"
        r"entryTimeframeValid[45]|entryLtf[45]\w*|armedEntry[45]\w*|"
        r"entryScanner[45]\w*|trackLtf[45]\w*|showLtf[45]\w*|ltf[45]\w*)\b",
        masked,
    )
    plot_calls = count_calls(masked, PLOT_CALL_PATTERN)
    plot_call_sites = count_plot_call_sites(masked)

    declaration = re.search(r"\bindicator\s*\((.*?)\)", masked, re.DOTALL)
    object_limits: dict[str, int] = {}
    for object_type in ("boxes", "lines", "labels"):
        match = (
            re.search(rf"\bmax_{object_type}_count\s*=\s*(\d+)", declaration.group(1))
            if declaration
            else None
        )
        if not match:
            errors.append(f"indicator declaration or max_{object_type}_count not found")
        else:
            object_limits[object_type] = int(match.group(1))
            if object_limits[object_type] > MAX_DRAWING_OBJECTS:
                errors.append(
                    f"max_{object_type}_count ({object_limits[object_type]}) "
                    f"exceeds {MAX_DRAWING_OBJECTS}"
                )

    if request_sites > MAX_REQUEST_CALL_SITES:
        errors.append(
            f"request call sites ({request_sites}) exceed conservative "
            f"{MAX_REQUEST_CALL_SITES}-call-site guard"
        )
    expected_counts = {
        "request.security": (security, EXPECTED_SECURITY_CALL_SITES),
        "request.security_lower_tf": (lower_tf, EXPECTED_LOWER_TF_CALL_SITES),
        "lower-timeframe tuple elements": (tuple_elements, EXPECTED_LOWER_TF_TUPLE_ELEMENTS),
        "HTF bias request slots": (htf_bias_requests, EXPECTED_HTF_BIAS_REQUESTS),
        "HTF context request slots": (htf_context_requests, EXPECTED_HTF_CONTEXT_REQUESTS),
        "LTF entry request slots": (entry_ltf_requests, EXPECTED_ENTRY_LTF_REQUESTS),
        "LTF projection request slots": (projection_ltf_requests, EXPECTED_PROJECTION_LTF_REQUESTS),
        "isolated LTF scanner state objects": (entry_scanner_states, EXPECTED_ENTRY_SCANNER_STATES),
        "shared LTF scanner processor calls": (entry_scanner_calls, EXPECTED_ENTRY_SCANNER_CALLS),
        "alertcondition": (alertconditions, EXPECTED_ALERTCONDITION_CALL_SITES),
        "dynamic alert": (dynamic_alerts, EXPECTED_DYNAMIC_ALERT_CALL_SITES),
        "persistent lazy array declarations": (len(persistent_array_declarations), EXPECTED_PERSISTENT_ARRAYS),
        "first-bar array initialization blocks": (first_bar_array_init_blocks, EXPECTED_FIRST_BAR_ARRAY_INIT_BLOCKS),
        "lazy LTF scanner states": (lazy_scanner_states, EXPECTED_LAZY_SCANNER_STATES),
        "initialized LTF scanner states": (initialized_scanner_states, EXPECTED_LAZY_SCANNER_STATES),
        "LTF entry timestamp casts": (entry_timestamp_casts, EXPECTED_ENTRY_LTF_REQUESTS),
        "LTF projection timestamp casts": (projection_timestamp_casts, EXPECTED_PROJECTION_LTF_REQUESTS),
    }
    for name, (actual, expected) in expected_counts.items():
        if actual != expected:
            errors.append(f"{name} count is {actual}; expected {expected} for the three-slot configuration")
    if while_loops:
        errors.append(f"PineTS-incompatible while loops remain: {while_loops}")
    if declared_arrays.keys() != initialized_arrays.keys():
        missing = sorted(declared_arrays.keys() - initialized_arrays.keys())
        extra = sorted(initialized_arrays.keys() - declared_arrays.keys())
        errors.append(f"persistent array initialization mismatch; missing={missing[:8]}, extra={extra[:8]}")
    elif declared_arrays != initialized_arrays:
        errors.append("persistent array declarations and first-bar initializer element types differ")
    if len(htf_bias_request_lines) != EXPECTED_HTF_BIAS_REQUESTS:
        errors.append("HTF bias request calls must remain top-level declarations, not local conditional statements")
    if legacy_slot_four_or_five:
        errors.append(f"legacy four/five-slot identifier remains: {legacy_slot_four_or_five.group(0)}")
    if tuple_elements > MAX_REQUEST_TUPLE_ELEMENTS:
        errors.append(
            f"request tuple elements ({tuple_elements}) exceed {MAX_REQUEST_TUPLE_ELEMENTS}"
        )
    if plot_call_sites > MAX_PLOT_CALL_SITES:
        errors.append(
            f"plot-producing call sites ({plot_call_sites}) exceed "
            f"the {MAX_PLOT_CALL_SITES}-call-site regression guard"
        )
    if object_limits.get("boxes", 0) < MIN_CONFIGURED_BOXES:
        errors.append(
            f"max_boxes_count ({object_limits.get('boxes', 'missing')}) is below "
            f"the documented {MIN_CONFIGURED_BOXES}-box budget"
        )
    if object_limits.get("lines", 0) < MIN_CONFIGURED_LINES:
        errors.append(
            f"max_lines_count ({object_limits.get('lines', 'missing')}) is below "
            f"the documented {MIN_CONFIGURED_LINES}-line budget"
        )

    print("Pine source static audit (not a parser or compiler)")
    print(f"  Source lines: {len(source.splitlines())}")
    print(f"  request.security call sites: {security}")
    print(f"  request.security_lower_tf call sites: {lower_tf}")
    print(f"  Combined request call sites: {request_sites}")
    print(f"  Lower-timeframe request tuple elements: {tuple_elements}/{MAX_REQUEST_TUPLE_ELEMENTS}")
    print(f"  HTF bias/context request slots: {htf_bias_requests}/{htf_context_requests}")
    print(f"  LTF entry/projection request slots: {entry_ltf_requests}/{projection_ltf_requests}")
    print(f"  Shared LTF scanner states/calls: {entry_scanner_states}/{entry_scanner_calls}")
    print(f"  alertcondition call sites: {alertconditions}")
    print(f"  Dynamic alert call sites: {dynamic_alerts}")
    print(f"  PineTS while-loop count: {while_loops}")
    print(f"  Persistent lazy array declarations / initializers: {len(declared_arrays)}/{len(initialized_arrays)}")
    print(f"  First-bar array initialization blocks: {first_bar_array_init_blocks}")
    print(f"  LTF scanner lazy states / constructors: {lazy_scanner_states}/{initialized_scanner_states}")
    print(f"  LTF entry/projection integer timestamp tuples: {entry_timestamp_casts}/{projection_timestamp_casts}")
    print(f"  Other plot-producing call sites: {plot_calls}")
    print(f"  Plot-producing call-site proxy: {plot_call_sites}/{MAX_PLOT_CALL_SITES}")
    print("  NOTE: Pine plot counts may exceed call-site counts for some series-valued plot arguments.")
    print(f"  Drawing object declarations: {object_limits or 'not detected'}")
    print(f"  Minimum documented line budget: {MIN_CONFIGURED_LINES}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1

    print("PASS: selected lexical, delimiter and resource guards are satisfied.")
    print("LIMIT: this does not establish Pine compiler or TradingView runtime correctness.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
