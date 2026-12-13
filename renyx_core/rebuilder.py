"""Tier 5: Span-based .rpy line rebuilder preserving indentation, speaker expressions,
Ren'Py tags, and trailing comments verbatim.
Lives inside `zaynix_engine/` with package-relative imports.
[ZAYNIX Engine v3.0.0 — Multi-Game Localization Pipeline]
"""
from . import config
from .guards_structural import validate_and_fix


def build_live_context_lines(src_lines: list[str], items: list[dict]) -> list[str]:
    """Reconstruct current line strings (supporting multiple spans per line) for live Repair context."""
    live = list(src_lines)
    by_line: dict[int, list[dict]] = {}
    for it in items:
        by_line.setdefault(it["line"], []).append(it)
    for lno, litems in by_line.items():
        if not (0 <= lno < len(live)):
            continue
        raw = live[lno]
        for it in sorted(litems, key=lambda x: x["span_start"], reverse=True):
            s, e = it["span_start"], it["span_end"]
            if 0 <= s < e <= len(raw):
                raw = raw[:s] + it["en"] + raw[e:]
        live[lno] = raw
    return live


def rebuild_clean(src_text: str, items: list[dict], mapping: dict[str, str]) -> tuple[str, list[dict]]:
    lines = src_text.split("\n")
    failed = []
    by_line: dict[int, list[dict]] = {}
    for it in items:
        by_line.setdefault(it["line"], []).append(it)

    for line_no, line_items in by_line.items():
        raw = lines[line_no]
        for it in sorted(line_items, key=lambda x: x["span_start"], reverse=True):
            sk = it["slot_key"]
            new_val = mapping.get(sk)
            if new_val is None or not new_val.strip():
                failed.append(it)
                continue
            fixed, warns, corrupted = validate_and_fix(it["orig_en"], new_val, quote_char=it.get("quote_char", '"'))
            if corrupted or not fixed.strip():
                config.log(f"! [Rebuilder] Rejected corrupted item {sk}: {warns}")
                failed.append(it)
                continue
            s, e = it["span_start"], it["span_end"]
            if s < 0 or e > len(raw) or s >= e:
                failed.append(it)
                continue
            raw = raw[:s] + fixed + raw[e:]
        lines[line_no] = raw
    return "\n".join(lines), failed
