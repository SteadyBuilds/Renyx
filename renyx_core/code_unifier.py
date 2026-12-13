"""Tier 1: Generic audit-marker stripper and optional profile-gated variable unifier
for `if renpy.loadable("patch.rpy"): ... else:` blocks.
[ZAYNIX Engine v3.0.0 — Multi-Game Localization Pipeline]
"""
import re
from . import config

PATCH_IF_RE  = re.compile(r'^\ufeff?(\s*)if\s+(not\s+)?renpy\.loadable\(\s*["\']patch\.rpy["\']\s*\)\s*:(?:\s*#.*)?$')
ELSE_LINE_RE = re.compile(r'^(\s*)else\s*:(?:\s*#.*)?$')

PRIOR_MARKER_LINE_RE = re.compile(
    r'^\ufeff?\s*#\s*(?:RELATIONSHIP UNFIXED|UNTRANSLATED|ENGLISH_OVERLOAD)(?:\s*\[[^\]]*\])?\s*:.*$'
)

# Generic unifiable Ren'Py script variable pattern ($ *_name, $ *_quest*, $ *_title, $ *_rel*, etc.)
_UNIFIABLE_VAR_RE = re.compile(
    r"""^(\s*\$\s*([A-Za-z_]\w*(?:quest\w*|_name|_title|_rel(?:ation)?\w*|_label\w*|_speaker\w*|_nick\w*))\s*=\s*)(["'])((?:(?!\3)[^\\]|\\.)*)\3(\s*(?:#.*)?)$""",
    re.IGNORECASE,
)


def strip_prior_audit_markers(text: str) -> str:
    return "\n".join(ln for ln in text.split("\n") if not PRIOR_MARKER_LINE_RE.match(ln))


def _direct_child_indent(lines: list[str], idxs: list[int], base_indent: int) -> int | None:
    """Return the indentation level of direct child statements in a branch block."""
    for idx in idxs:
        raw = lines[idx]
        st = raw.lstrip()
        if st and not st.startswith("#"):
            ind = len(raw) - len(st)
            if ind > base_indent:
                return ind
    return None


def unify_patch_code_vars(text: str) -> tuple[str, int]:
    """Optionally unify top-level `$ *_name` / `$ *_quest*` / `$ *_title` / `$ *_rel*` string
    assignments inside `patch.rpy` blocks ONLY when the active profile sets
    `"code_unifier_enabled": true` (default `false` in V3.0).
    """
    prof = getattr(config, "ACTIVE_PROFILE", None)
    enabled = prof.code_unifier_enabled if prof is not None else False
    if not enabled:
        return text, 0

    cfg = prof.config if prof is not None else {}
    raw_fallbacks = cfg.get("code_unifier_var_fallbacks") or {}
    var_fallbacks = {str(k).strip().lower(): str(v) for k, v in raw_fallbacks.items() if str(k).strip()}

    prot_var_pat_str = str(cfg.get("code_unifier_protected_var_regex") or "").strip()
    poison_pat_str = str(cfg.get("code_unifier_poison_regex") or "").strip()
    prot_var_re = re.compile(prot_var_pat_str, re.IGNORECASE) if prot_var_pat_str else None
    poison_re = re.compile(poison_pat_str, re.IGNORECASE) if poison_pat_str else None

    lines = text.split("\n")
    n = len(lines)
    changed = 0
    i = 0
    while i < n:
        pm = PATCH_IF_RE.match(lines[i])
        if not pm:
            i += 1
            continue
        base_indent = len(pm.group(1))
        inverted = bool(pm.group(2))
        if_lines, else_lines = [], []
        j = i + 1
        section = "if"
        while j < n:
            raw = lines[j]
            st = raw.lstrip()
            if st and not st.startswith("#"):
                ind = len(raw) - len(st)
                em = ELSE_LINE_RE.match(raw)
                if em and len(em.group(1)) == base_indent and section != "else":
                    section = "else"
                    j += 1
                    continue
                elif_m = re.match(r"^(\s*)elif\b", raw)
                if elif_m and len(elif_m.group(1)) == base_indent and section != "else":
                    section = "elif"
                    j += 1
                    continue
                if ind <= base_indent:
                    break
            if section == "else":
                else_lines.append(j)
            elif section == "if":
                if_lines.append(j)
            j += 1

        patch_idxs = else_lines if inverted else if_lines
        clean_idxs = if_lines if inverted else else_lines

        clean_top_ind = _direct_child_indent(lines, clean_idxs, base_indent)
        patch_top_ind = _direct_child_indent(lines, patch_idxs, base_indent)

        clean_by_var: dict[str, tuple[str, str]] = {}
        if clean_top_ind is not None:
            for ci in clean_idxs:
                raw_c = lines[ci]
                if len(raw_c) - len(raw_c.lstrip()) != clean_top_ind:
                    continue
                m = _UNIFIABLE_VAR_RE.match(raw_c)
                if m:
                    var_name = m.group(2)
                    c_str = m.group(4)
                    if prot_var_re and poison_re and prot_var_re.match(var_name) and poison_re.search(c_str):
                        continue
                    clean_by_var[var_name] = (m.group(3), c_str)

        if patch_top_ind is not None and clean_by_var:
            for pi in patch_idxs:
                raw_p = lines[pi]
                if len(raw_p) - len(raw_p.lstrip()) != patch_top_ind:
                    continue
                m = _UNIFIABLE_VAR_RE.match(raw_p)
                if m:
                    var_name = m.group(2)
                    clean_val = clean_by_var.get(var_name)
                    if clean_val is not None:
                        c_quote, c_str = clean_val
                        if m.group(4) != c_str:
                            p_quote = m.group(3)
                            val_out = c_str if p_quote == c_quote else c_str.replace(p_quote, "\\" + p_quote)
                            lines[pi] = f"{m.group(1)}{p_quote}{val_out}{p_quote}{m.group(5)}"
                            changed += 1

        if patch_top_ind is not None and var_fallbacks:
            for pi in patch_idxs:
                raw_p = lines[pi]
                if len(raw_p) - len(raw_p.lstrip()) != patch_top_ind:
                    continue
                m = _UNIFIABLE_VAR_RE.match(raw_p)
                if m and m.group(2) not in clean_by_var:
                    vlow = m.group(2).lower()
                    cur_v = m.group(4).strip()
                    canon_v = var_fallbacks.get(vlow)
                    if canon_v and cur_v != canon_v:
                        p_quote = m.group(3)
                        lines[pi] = f"{m.group(1)}{p_quote}{canon_v}{p_quote}{m.group(5)}"
                        changed += 1
        i = j

    return "\n".join(lines), changed
