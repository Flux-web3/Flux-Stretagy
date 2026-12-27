#!/usr/bin/env python3
"""Split the canonical Pine source into a TradingView library plus an importing indicator.

Why: TradingView rejects the single-file script with CE10117 (compiled IL tokens above
100,256). Official documentation states that libraries compile separately and that imported
library code does not count toward the importing script's token limit (the total of imported
libraries is capped at 1,000,000 tokens instead). Character minification does not help.

What it does (deterministic, from the canonical source only):
* every user-defined type moves to the library as ``export type``;
* a function moves to the library when it is closed over parameters or over global values that
  can be passed explicitly, does not call ``input.*`` or ``request.*``, does not read the
  *history* of a non-built-in global, and every user function it calls also moves;
* each global value a moved function (or anything it calls) reads becomes an explicit leading
  parameter with an explicit type. Arrays and drawings remain the same references, so mutations
  are unchanged; scalars are passed by value, which is identical because Pine functions cannot
  assign globals;
* the indicator keeps every input, ``var`` declaration, ``request.*`` call, global statement and
  output, and calls the moved functions through the import alias.

Why functions that read a non-built-in global's history stay: Pine documents that every function
parameter has its own history buffer per call, and that the buffer becomes inconsistent when the
call is *not* evaluated on every closing tick. A blanket "stay" rule avoids that case. It is
conservative, not proven necessary: the three functions it retains today (f_analyze_first_leg,
f_process_equal_liquidity_pools, f_process_double_leg) are all called on every bar, where the
documented parameter history is consistent. Moving them is untested, not known to be wrong.

Two builds are generated, both publishable under the same library title:
* ``primary``: library version 1;
* ``fallback``: library version 2. It also keeps the five functions that read built-in history at
  dynamic offsets in the indicator. Use it only if TradingView rejects the primary build. Its
  library exports a marker the fallback indicator calls, so the fallback indicator cannot
  compile against the primary library; the primary indicator needs functions the fallback
  library does not export, so the reverse mix-up cannot compile either.

TradingView assigns library version numbers itself (each update increments the number). The import
line must match the number TradingView shows; see docs/TRADINGVIEW_TEST_GUIDE.md.

The library must be published (privately is sufficient) before the indicator can import it.

CLI: no flag reports sizes; ``--check`` verifies committed files; ``--write`` regenerates them.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "pine" / "liquidity_structure_engine.pine"
INDICATOR_OUTPUT = ROOT / "pine" / "liquidity_structure_engine_tradingview.pine"
LIBRARY_OUTPUT = ROOT / "pine" / "liquidity_structure_engine_tradingview_core_library.pine"
LIBRARY_NAME = "LiquidityStructureEngineCore"
LIBRARY_ALIAS = "core"
USERNAME_PLACEHOLDER = "YOUR_TRADINGVIEW_USERNAME"
FALLBACK_MARKER = "f_fallback_build_marker"


@dataclass(frozen=True)
class Variant:
    name: str
    library_version: int
    indicator_output: Path
    library_output: Path
    keep: tuple[str, ...] = ()
    shorttitle_suffix: str = ""
    marker: str = ""  # exported by the library and called by the indicator of this variant only


PRIMARY = Variant("primary", 1, INDICATOR_OUTPUT, LIBRARY_OUTPUT)
FALLBACK = Variant(
    "fallback",
    2,
    ROOT / "pine" / "liquidity_structure_engine_tradingview_fallback.pine",
    ROOT / "pine" / "liquidity_structure_engine_tradingview_fallback_core_library.pine",
    # Functions that read built-in history (high[offset], time[offset], ...) at dynamic offsets.
    keep=(
        "f_scan_first_leg",
        "f_process_pending_mitigation_targets",
        "f_second_leg_extreme_protected",
        "f_emit_double_leg_setup",
        "f_confirmed_htf_context",
    ),
    shorttitle_suffix=" FALLBACK",
    marker=FALLBACK_MARKER,
)
VARIANTS = (PRIMARY, FALLBACK)

TOKEN_RE = re.compile(
    r"""(?P<ws>[ \t\r\n]+)|(?P<comment>//[^\n]*)|(?P<string>"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')"""
    r"""|(?P<color>\#[0-9a-fA-F]{6,8}\b)|(?P<number>\d+\.\d*(?:[eE][-+]?\d+)?|\.\d+|\d+(?:[eE][-+]?\d+)?)"""
    r"""|(?P<ident>[A-Za-z_][A-Za-z_0-9]*)|(?P<op>:=|==|!=|<=|>=|=>|\+=|-=|\*=|/=|%=|[-+*/%<>=?:,.()\[\]{}])"""
)
FUNCTION_HEAD_RE = re.compile(r"^([A-Za-z_]\w*)\((.*)\)\s*=>(.*)$")
TYPE_HEAD_RE = re.compile(r"^type\s+([A-Za-z_]\w*)")
TYPE_EXPR = r"(?:(?:simple|series)\s+)?[A-Za-z_][\w.]*(?:<[^=]*?>)?"
LOCAL_TYPED_RE = re.compile(rf"^\s*(?:var\s+|varip\s+)?{TYPE_EXPR}\s+([A-Za-z_]\w*)\s*=(?![=>])")
LOCAL_UNTYPED_RE = re.compile(r"^\s*(?:var\s+|varip\s+)?([A-Za-z_]\w*)\s*=(?![=>])")
LOCAL_TUPLE_RE = re.compile(r"^\s*\[([^\]]*)\]\s*=(?![=>])")
FOR_RE = re.compile(r"^\s*for\s+(?:\[([^\]]*)\]|([A-Za-z_]\w*))\s*(?:=|in\b)")
GLOBAL_TYPED_RE = re.compile(rf"^(?:var\s+|varip\s+)?({TYPE_EXPR})\s+([A-Za-z_]\w*)\s*=(?![=>])\s*(.*)$")
GLOBAL_UNTYPED_RE = re.compile(r"^(?:var\s+|varip\s+)?([A-Za-z_]\w*)\s*=(?![=>])\s*(.*)$")
INPUT_TYPES = {
    "input.int": "int",
    "input.float": "float",
    "input.bool": "bool",
    "input.color": "color",
    "input.string": "string",
    "input.timeframe": "string",
    "input.session": "string",
    "input.symbol": "string",
    "input.text_area": "string",
    "input.source": "float",
    "input.price": "float",
    "input.time": "int",
}


@dataclass
class Unit:
    start: int  # zero-based line index
    lines: list[str]
    kind: str  # function | type | other
    name: str | None = None
    params: str = ""


@dataclass
class Analysis:
    units: list[Unit]
    functions: dict[str, Unit]
    types: list[str]
    global_types: dict[str, str]
    moved: list[str]
    kept: dict[str, str]
    extra_params: dict[str, list[str]] = field(default_factory=dict)
    duplicated: list[str] = field(default_factory=list)


def lex(text: str):
    position = 0
    while position < len(text):
        match = TOKEN_RE.match(text, position)
        if match is None:
            raise ValueError(f"Unlexable Pine text near: {text[position:position + 40]!r}")
        yield match.lastgroup, match.group(0), match.start(), match.end()
        position = match.end()


def code_tokens(text: str) -> list[str]:
    return [value for kind, value, _, _ in lex(text) if kind not in ("ws", "comment")]


def split_units(source: str) -> list[Unit]:
    units: list[Unit] = []
    for index, line in enumerate(source.split("\n")):
        stripped = line.strip()
        if units and (not stripped or line[:1].isspace() or stripped.startswith("//")):
            units[-1].lines.append(line)
            continue
        match = FUNCTION_HEAD_RE.match(line)
        if match:
            units.append(Unit(index, [line], "function", match.group(1), match.group(2)))
            continue
        match = TYPE_HEAD_RE.match(line)
        if match:
            units.append(Unit(index, [line], "type", match.group(1)))
            continue
        units.append(Unit(index, [line], "other"))
    return units


def split_top_level_commas(text: str) -> list[str]:
    parts, depth, current = [], 0, ""
    for character in text:
        if character in "([<{":
            depth += 1
        elif character in ")]>}":
            depth -= 1
        if character == "," and depth == 0:
            parts.append(current)
            current = ""
        else:
            current += character
    if current.strip():
        parts.append(current)
    return [part.strip() for part in parts]


def param_names(params: str) -> list[str]:
    names = []
    for part in split_top_level_commas(params):
        declaration = part.split("=")[0].split()
        names.append(declaration[-1])
    return names


def strip_comment(line: str) -> str:
    return "".join(value for kind, value, _, _ in lex(line) if kind != "comment")


def local_names(unit: Unit) -> set[str]:
    names = set(param_names(unit.params))
    for line in unit.lines[1:]:
        code = strip_comment(line)
        for pattern in (LOCAL_TYPED_RE, LOCAL_UNTYPED_RE):
            match = pattern.match(code)
            if match:
                names.add(match.group(1))
        match = LOCAL_TUPLE_RE.match(code)
        if match:
            names.update(name.strip() for name in match.group(1).split(","))
        match = FOR_RE.match(code)
        if match:
            names.update(name.strip() for name in (match.group(1) or match.group(2)).split(","))
    return names


def identifier_references(text: str) -> list[tuple[str, bool]]:
    """Return (identifier, followed_by_history_bracket) for non-member identifiers."""
    tokens = code_tokens(text)
    references = []
    for index, token in enumerate(tokens):
        if not re.fullmatch(r"[A-Za-z_]\w*", token) or (index and tokens[index - 1] == "."):
            continue
        if index + 1 < len(tokens) and tokens[index + 1] == ".":
            continue  # namespace or object member access root handled below
        references.append((token, index + 1 < len(tokens) and tokens[index + 1] == "["))
    # object roots such as store.ids: include the root identifier
    for index, token in enumerate(tokens[:-1]):
        if tokens[index + 1] == "." and re.fullmatch(r"[A-Za-z_]\w*", token) and (index == 0 or tokens[index - 1] != "."):
            references.append((token, False))
    return references


def global_declarations(units: list[Unit]) -> dict[str, str]:
    declared: dict[str, str] = {}
    for unit in units:
        if unit.kind != "other":
            continue
        for line in unit.lines:
            if not line or line[:1].isspace() or line.lstrip().startswith("//"):
                continue
            code = strip_comment(line).rstrip()
            match = GLOBAL_TYPED_RE.match(code)
            if match and match.group(1) not in ("var", "varip", "if", "for", "else", "while", "switch"):
                declared[match.group(2)] = match.group(1)
                continue
            match = GLOBAL_UNTYPED_RE.match(code)
            if match:
                expression = match.group(2)
                inferred = ""
                call = re.match(r"(input\.\w+)\s*\(", expression)
                if call:
                    inferred = INPUT_TYPES.get(call.group(1), "")
                declared.setdefault(match.group(1), inferred)
                continue
            match = LOCAL_TUPLE_RE.match(code)
            if match:
                for name in match.group(1).split(","):
                    declared.setdefault(name.strip(), "")
    return declared


def analyse(source: str, keep: tuple[str, ...] = ()) -> Analysis:
    units = split_units(source)
    functions = {unit.name: unit for unit in units if unit.kind == "function"}
    types = [unit.name for unit in units if unit.kind == "type"]
    global_types = global_declarations(units)
    global_names = set(global_types)
    unknown = sorted(set(keep) - set(functions))
    if unknown:
        raise ValueError("Functions to keep do not exist in the canonical source: " + ", ".join(unknown))

    free_globals: dict[str, set[str]] = {}
    callees: dict[str, set[str]] = {}
    kept: dict[str, str] = {}
    for name, unit in functions.items():
        body = "\n".join(unit.lines)
        body_code = "\n".join(strip_comment(line) for line in unit.lines)
        locals_ = local_names(unit)
        references = identifier_references(body_code)
        free_globals[name] = {ident for ident, _ in references if ident in global_names and ident not in locals_}
        callees[name] = {ident for ident, _ in references if ident in functions and ident != name}
        history_globals = sorted({ident for ident, history in references if history and ident in free_globals[name]})
        if name in keep:
            kept[name] = "kept in indicator by request"
        elif "input." in body_code:
            kept[name] = "calls input.*"
        elif "request." in body_code:
            kept[name] = "calls request.*"
        elif history_globals:
            kept[name] = "reads history of global series " + ", ".join(history_globals)
        del body

    # A library cannot call back into the indicator: keep callers of kept functions.
    changed = True
    while changed:
        changed = False
        for name in functions:
            if name in kept:
                continue
            blocking = sorted(callee for callee in callees[name] if callee in kept)
            if blocking:
                kept[name] = "calls indicator-resident " + ", ".join(blocking)
                changed = True

    moved = [name for name in functions if name not in kept]
    needs: dict[str, set[str]] = {name: set(free_globals[name]) for name in moved}
    changed = True
    while changed:
        changed = False
        for name in moved:
            for callee in callees[name]:
                if callee in needs and not needs[callee] <= needs[name]:
                    needs[name] |= needs[callee]
                    changed = True

    missing = sorted({glob for name in moved for glob in needs[name] if not global_types.get(glob)})
    if missing:
        raise ValueError("Globals read by library functions need explicit declared types: " + ", ".join(missing))

    analysis = Analysis(units, functions, types, global_types, moved, kept)
    order = {name: index for index, name in enumerate(global_types)}
    analysis.extra_params = {name: sorted(needs[name], key=lambda glob: order[glob]) for name in moved}
    analysis.duplicated = choose_indicator_copies(analysis)
    return analysis


def choose_indicator_copies(analysis: Analysis) -> list[str]:
    """Keep an indicator-resident copy of small, heavily called helpers.

    Calling the library copy from the indicator costs every injected global argument at every
    call site. When that repeated cost exceeds the helper's own body, an identical copy that reads
    the globals directly is cheaper. The library still keeps its copy for library callers.
    """
    calls: dict[str, int] = {name: 0 for name in analysis.moved}
    moved = set(analysis.moved)
    for unit in analysis.units:
        if unit.kind == "function" and unit.name in moved:
            continue
        tokens = code_tokens("\n".join(strip_comment(line) for line in unit.lines))
        for index, token in enumerate(tokens[:-1]):
            if token in calls and tokens[index + 1] == "(" and (index == 0 or tokens[index - 1] != "."):
                calls[token] += 1
    copies = []
    for name in analysis.moved:
        extras = len(analysis.extra_params[name])
        body_cost = len(code_tokens("\n".join(analysis.functions[name].lines)))
        if extras and calls[name] * extras * 2 > body_cost + 2 * extras:
            copies.append(name)
    return copies


def rewrite_code(text: str, analysis: Analysis, inside_library: bool) -> str:
    """Prefix types/functions with the alias (indicator) and inject explicit global arguments."""
    tokens = list(lex(text))
    moved = set(analysis.moved)
    types = set(analysis.types)
    significant = [index for index, token in enumerate(tokens) if token[0] not in ("ws", "comment")]
    previous_of: dict[int, int | None] = {}
    next_of: dict[int, int | None] = {}
    for position, index in enumerate(significant):
        previous_of[index] = significant[position - 1] if position else None
        next_of[index] = significant[position + 1] if position + 1 < len(significant) else None
    output: list[str] = []
    inject_after: dict[int, str] = {}
    for index, (kind, value, _, _) in enumerate(tokens):
        replacement = value
        if kind == "ident":
            previous = previous_of.get(index)
            following = next_of.get(index)
            after_dot = previous is not None and tokens[previous][1] == "."
            local_copy = not inside_library and value in analysis.duplicated
            if not after_dot and value in moved and not local_copy and following is not None and tokens[following][1] == "(":
                if not inside_library:
                    replacement = f"{LIBRARY_ALIAS}.{value}"
                extras = analysis.extra_params[value]
                if extras:
                    closing = next_of.get(following)
                    empty_call = closing is not None and tokens[closing][1] == ")"
                    inject_after[following] = ", ".join(extras) + ("" if empty_call else ", ")
            elif not after_dot and value in types and not inside_library:
                replacement = f"{LIBRARY_ALIAS}.{value}"
        output.append(replacement)
        if index in inject_after:
            output.append(inject_after[index])
    return "".join(output)


def library_signature(unit: Unit, analysis: Analysis) -> str:
    match = FUNCTION_HEAD_RE.match(unit.lines[0])
    assert match
    extras = [f"{analysis.global_types[glob]} {glob}" for glob in analysis.extra_params[unit.name]]
    params = ", ".join(extras + ([match.group(2)] if match.group(2).strip() else []))
    return f"{unit.name}({params}) =>{match.group(3)}"


def build(source: str, variant: Variant = PRIMARY) -> tuple[str, str, Analysis]:
    analysis = analyse(source, variant.keep)
    moved = set(analysis.moved)
    called_from_indicator: set[str] = set()

    indicator_parts: list[str] = []
    library_units: list[Unit] = []
    for unit in analysis.units:
        if unit.kind == "type" or (unit.kind == "function" and unit.name in moved):
            library_units.append(unit)
            if unit.name not in analysis.duplicated:
                continue
        text = "\n".join(unit.lines)
        for ident, _ in identifier_references("\n".join(strip_comment(line) for line in unit.lines)):
            if ident in moved:
                called_from_indicator.add(ident)
        indicator_parts.append(rewrite_code(text, analysis, inside_library=False))

    indicator = "\n".join(indicator_parts)
    header, _, rest = indicator.partition("\n")
    if header.strip() != "//@version=6":
        raise ValueError("Canonical source must start with //@version=6")
    import_line = f"import {USERNAME_PLACEHOLDER}/{LIBRARY_NAME}/{variant.library_version} as {LIBRARY_ALIAS}"
    declaration, _, remainder = rest.partition("\n")
    if not declaration.startswith("indicator("):
        raise ValueError("The indicator() declaration must directly follow //@version=6")
    if variant.shorttitle_suffix:
        declaration, replaced = re.subn(
            r'(shorttitle="[^"]*)"', lambda match: f'{match.group(1)}{variant.shorttitle_suffix}"', declaration
        )
        if replaced != 1:
            raise ValueError("The indicator() declaration must have exactly one shorttitle")
    if variant.marker:
        if re.search(rf"\b{variant.marker}\b", source):
            raise ValueError(f"{variant.marker} is reserved for the generator")
        import_line += f"\nint fallbackBuildMarker = {LIBRARY_ALIAS}.{variant.marker}({variant.library_version})"
    build_note = "" if variant is PRIMARY else f" {variant.name.upper()} BUILD, library version {variant.library_version}:"
    # Official Pine examples place import statements right after the declaration statement.
    indicator = "\n".join([
        header,
        "// GENERATED by scripts/build_tradingview_split.py from pine/liquidity_structure_engine.pine. Do not edit.",
        f"//{build_note} Publish pine/{variant.library_output.name} (privately is enough) and replace {USERNAME_PLACEHOLDER} below.",
        declaration,
        import_line,
        remainder,
    ])

    library_lines = [
        "//@version=6",
        "// GENERATED by scripts/build_tradingview_split.py from pine/liquidity_structure_engine.pine. Do not edit.",
        "// Core functions and types of the Liquidity & Market Structure Engine. Imported by",
        f"// pine/{variant.indicator_output.name}; it draws nothing on its own.{build_note.rstrip(chr(58))}",
        f"// @description Core state machines of the Liquidity & Market Structure Engine (private import for the indicator).",
        f'library("{LIBRARY_NAME}", overlay=true)',
        "",
    ]
    if variant.marker:
        library_lines += [f"export {variant.marker}(int build) => build", ""]
    for unit in library_units:
        text = "\n".join(unit.lines)
        if unit.kind == "type":
            library_lines.append("export " + text)
            continue
        signature = library_signature(unit, analysis)
        signature_head, arrow, inline_body = signature.partition("=>")
        inline_body = rewrite_code(inline_body, analysis, inside_library=True)
        rest = rewrite_code("\n".join(unit.lines[1:]), analysis, inside_library=True)
        body = signature_head + arrow + inline_body + ("\n" + rest if len(unit.lines) > 1 else "")
        prefix = "export " if unit.name in called_from_indicator else ""
        library_lines.append(prefix + body)
    library = "\n".join(library_lines).rstrip("\n") + "\n"
    if not indicator.endswith("\n"):
        indicator += "\n"
    return indicator, library, analysis


def lexical_token_count(text: str) -> int:
    return len(code_tokens(text))


def expected_outputs(source: str, variants: tuple[Variant, ...] = VARIANTS) -> dict[Path, str]:
    outputs: dict[Path, str] = {}
    for variant in variants:
        indicator, library, _ = build(source, variant)
        for path, text in ((variant.indicator_output, indicator), (variant.library_output, library)):
            if path in outputs:
                raise ValueError(f"Two variants write the same file: {path.name}")
            outputs[path] = text
    return outputs


def stale_outputs(expected: dict[Path, str]) -> list[str]:
    """Describe every missing or differing file; naming a primary/fallback mix-up explicitly."""
    problems = []
    for path, text in expected.items():
        if not path.is_file():
            problems.append(f"{path.name} is missing")
            continue
        actual = path.read_text(encoding="utf-8")
        if actual == text:
            continue
        twin = next((other.name for other, other_text in expected.items() if other != path and other_text == actual), None)
        problems.append(f"{path.name} contains the generated text of {twin}" if twin else f"{path.name} is stale")
    return problems


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--variant", choices=[variant.name for variant in VARIANTS] + ["all"], default="all")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="exit 1 if a committed output differs from a fresh build")
    mode.add_argument("--write", action="store_true", help="regenerate the selected outputs")
    arguments = parser.parse_args(argv)
    selected = tuple(variant for variant in VARIANTS if arguments.variant in (variant.name, "all"))
    source = SOURCE.read_text(encoding="utf-8")

    if arguments.check:
        problems = stale_outputs(expected_outputs(source, selected))
        for problem in problems:
            print(f"ERROR: {problem}; run python scripts/build_tradingview_split.py --write")
        if not problems:
            print(f"OK: TradingView outputs are current ({', '.join(variant.name for variant in selected)}).")
        return 1 if problems else 0
    if arguments.write:
        for path, text in expected_outputs(source, selected).items():
            path.write_text(text, encoding="utf-8")
            print(f"Wrote {path.relative_to(ROOT)} ({len(text):,} characters).")
        return 0

    print("canonical lexical tokens", lexical_token_count(source))
    for variant in selected:
        indicator, library, result = build(source, variant)
        print(f"{variant.name}: library version {variant.library_version}; moved {len(result.moved)}, kept {len(result.kept)}, "
              f"indicator copies {result.duplicated}; lexical tokens indicator {lexical_token_count(indicator)}, "
              f"library {lexical_token_count(library)}")
        for name, reason in result.kept.items():
            print(f"  kept {name}: {reason}")
    print("Lexical tokens are source tokens, not TradingView's compiled IL count.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
