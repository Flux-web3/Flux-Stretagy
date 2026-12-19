#!/usr/bin/env python3
"""Build the two platform deliverables from the readable canonical Pine source.

* TradingView: pine/liquidity_structure_engine_tradingview.pine, a verbatim copy
  of the canonical source. TradingView limits compiled IL tokens, which
  identifier length and comments do not affect, so it stays readable.
* Vela: pine/liquidity_structure_engine_vela.pine, the size-limited export.
  This is a lexical identifier minifier, not a Pine compiler. It preserves
  string literals and the //@version directive, renames declared user symbols,
  and removes comments/blank lines.

The canonical source remains authoritative; never edit either output by hand.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "pine" / "liquidity_structure_engine.pine"
OUTPUT = ROOT / "pine" / "liquidity_structure_engine_vela.pine"
TRADINGVIEW_OUTPUT = ROOT / "pine" / "liquidity_structure_engine_tradingview.pine"
ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
ALIAS_LETTERS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
PINE_RESERVED = {
    "if", "or", "in", "to", "by", "as", "na", "nz", "ta", "pi",
    "do", "of",
}
MAX_CHARS = 200_000

# Preserve built-in/enum namespace members even when a script-local identifier
# has the same spelling (e.g., local "atr" must not rewrite ta.atr()).
# Keep this rule mirrored in any non-Python tooling that regenerates the export.
BUILTIN_QUALIFIERS = (
    "alert", "array", "barmerge", "barstate", "chart", "color", "currency",
    "dayofweek", "display", "extend", "font", "format", "input", "label",
    "line", "linefill", "location", "log", "map", "math", "matrix", "month",
    "order", "plot", "polyline", "position", "request", "runtime", "scale",
    "session", "size", "str", "strategy", "syminfo", "ta", "table", "text",
    "ticker", "timeframe", "weekofyear", "xloc", "year", "yloc",
)
NAMESPACE_MEMBER_RE = re.compile(
    r"\b(?:" + "|".join(map(re.escape, BUILTIN_QUALIFIERS)) + r")\s*\.\s*$"
)


def collect_symbols(source: str) -> list[str]:
    """Collect declared variables, functions, parameters, UDTs and UDT fields."""
    symbols: list[str] = []
    seen: set[str] = set()

    def add(name: str) -> None:
        if name and re.fullmatch(r"[A-Za-z_]\w*", name) and name not in seen:
            seen.add(name)
            symbols.append(name)

    for line in source.splitlines():
        match = re.match(
            r"\s*(?:(?:var|varip|const)\s+)?"
            r"(?:(?:bool|int|float|string|color|line|label|box|linefill|table|"
            r"array<[^>]+>|map<[^>]+>|matrix<[^>]+>|[A-Z]\w*)\s+)?"
            r"([A-Za-z_]\w*)\s*(?::=|=(?!=))",
            line,
        )
        if match:
            add(match.group(1))

        match = re.match(r"\s*([A-Za-z_]\w*)\s*\((.*)\)\s*=>", line)
        if match:
            add(match.group(1))
            for parameter in re.findall(r"[A-Za-z_]\w*(?=\s*(?:,|$))", match.group(2)):
                add(parameter)

        match = re.match(r"\s*for\s+([A-Za-z_]\w*)\s*=", line)
        if match:
            add(match.group(1))

        match = re.match(r"\s*\[([^\]]+)\]\s*=", line)
        if match:
            for name in match.group(1).split(","):
                add(name.strip())

    for match in re.finditer(r"^type\s+([A-Za-z_]\w*)", source, re.MULTILINE):
        add(match.group(1))

    in_type = False
    for line in source.splitlines():
        if re.match(r"^type\s+", line):
            in_type = True
            continue
        if in_type and line and not line[0].isspace():
            in_type = False
        if in_type:
            match = re.match(
                r"\s+(?:int|float|bool|string|color|line|label|box|array<[^>]+>)"
                r"\s+([A-Za-z_]\w*)",
                line,
            )
            if match:
                add(match.group(1))

    return symbols


def build_mapping(source: str) -> dict[str, str]:
    symbols = collect_symbols(source)
    existing_tokens = set(re.findall(r"\b[A-Za-z_]\w*\b", source))
    mapping: dict[str, str] = {}
    index = 0

    while len(mapping) < len(symbols):
        if index >= len(ALIAS_LETTERS) * len(ALPHABET):
            raise ValueError("Too many declared symbols for the two-character Vela alias space.")
        alias = ALIAS_LETTERS[index // len(ALPHABET)] + ALPHABET[index % len(ALPHABET)]
        index += 1
        if alias not in existing_tokens and alias not in PINE_RESERVED:
            mapping[symbols[len(mapping)]] = alias

    return mapping


def rewrite_identifiers(source: str, mapping: dict[str, str], strip_comments: bool) -> str:
    """Rewrite code identifiers without touching strings or compiler directives."""
    output: list[str] = []
    state = "code"
    escaped = False
    index = 0

    while index < len(source):
        char = source[index]
        following = source[index + 1] if index + 1 < len(source) else ""

        if state == "string":
            output.append(char)
            index += 1
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                state = "code"
            continue

        if char == "/" and following == "/":
            if source.startswith("//@version=", index):
                end = source.find("\n", index)
                if end == -1:
                    output.append(source[index:])
                    index = len(source)
                else:
                    output.append(source[index:end + 1])
                    index = end + 1
                continue

            end = source.find("\n", index)
            if end == -1:
                if not strip_comments:
                    output.append(source[index:])
                index = len(source)
            else:
                if not strip_comments:
                    output.append(source[index:end])
                output.append("\n")
                index = end + 1
            continue

        if char == '"':
            output.append(char)
            state = "string"
            index += 1
            continue

        if char.isalpha() or char == "_":
            end = index + 1
            while end < len(source) and (source[end].isalnum() or source[end] == "_"):
                end += 1
            token = source[index:end]
            prefix = source[max(0, index - 96):index]
            is_builtin_member = bool(NAMESPACE_MEMBER_RE.search(prefix))
            output.append(token if is_builtin_member else mapping.get(token, token))
            index = end
            continue

        output.append(char)
        index += 1

    return "".join(output)


def minify(source: str) -> str:
    mapping = build_mapping(source)
    rewritten = rewrite_identifiers(source, mapping, strip_comments=True)
    compact = "\n".join(line for line in rewritten.splitlines() if line.strip())
    compact = compact.rstrip() + "\n"

    if not compact.startswith("//@version=6\n"):
        raise ValueError("The compact export must begin with //@version=6.")
    if len(compact) > MAX_CHARS:
        raise ValueError(
            f"Compact export is {len(compact):,} characters; Vela limit is {MAX_CHARS:,}."
        )

    reverse_mapping = {alias: name for name, alias in mapping.items()}
    expanded = rewrite_identifiers(compact, reverse_mapping, strip_comments=False)
    expected = rewrite_identifiers(source, {}, strip_comments=True)
    expected = "\n".join(line for line in expected.splitlines() if line.strip())
    expected = expected.rstrip() + "\n"
    if expanded != expected:
        raise ValueError("Identifier minification failed its source round-trip check.")
    return compact


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify the committed compact export matches the canonical source",
    )
    args = parser.parse_args()

    if not SOURCE.is_file():
        print(f"ERROR: canonical source not found: {SOURCE}", file=sys.stderr)
        return 1

    source = SOURCE.read_text(encoding="utf-8")
    compact = minify(source)

    if args.check:
        for path, expected, label in (
            (OUTPUT, compact, "Vela export"),
            (TRADINGVIEW_OUTPUT, source, "TradingView script"),
        ):
            if not path.is_file():
                print(f"ERROR: {label} not found: {path}", file=sys.stderr)
                return 1
            if path.read_text(encoding="utf-8") != expected:
                print(f"ERROR: {label} is stale; run python scripts/build_vela_compact.py")
                return 1
        print(f"OK: Vela export is current ({len(compact):,} characters; limit {MAX_CHARS:,}).")
        print(f"OK: TradingView script matches the canonical source ({len(source):,} characters).")
        return 0

    OUTPUT.write_text(compact, encoding="utf-8")
    TRADINGVIEW_OUTPUT.write_text(source, encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)} ({len(compact):,} characters).")
    print(f"Wrote {TRADINGVIEW_OUTPUT.relative_to(ROOT)} ({len(source):,} characters).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
