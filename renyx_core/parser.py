"""Tier 1: Ren'Py .rpy structural extractor with smart patch.rpy vs. else: diffing,
profile-driven alias + homoglyph + multi-word/quoted speaker normalization, vocative/menu
addressee inference, mixed-group address tracking, and self-talk detection.
[ZAYNIX Engine v3.0.0 — Multi-Game Localization Pipeline]
"""
import hashlib
import re
from . import config
from .canon import (
    MC_SPEAKERS,
    canonical_character_id,
    get_speaker_alias_map,
    get_speaker_role_map,
    get_vocative_name_map,
    is_intimacy_context,
    normalize_speaker_name,
    resolve_canonical_placeholders,
    speaker_role_for,
)
from .code_unifier import ELSE_LINE_RE, PATCH_IF_RE
from .guards_structural import is_asset_or_path, strip_renpy_tags

SKIP_LINE_RE = re.compile(
    r"^\ufeff?\s*(#|image\s|define\s|default\s|transform\s|init\s|style\s|scene\s|show\s|hide\s|"
    r"play\s|stop\s|queue\s|with\s|pause\s|\$\s|jump\s|call\s|return\b|pass\b|"
    r"window\s|nvl\s|menu\s*:|label\s|if\s|elif\s|else\s*:|python\b|screen\s|"
    r"voice\s|renpy\.|add\s|key\s|timer\s|frame\b|vbox\b|hbox\b|fixed\b|textbutton\s|"
    r"layeredimage\s|camera\b)"
)

_SKIP_BLOCK_HEADER_RE = re.compile(
    r"^\ufeff?(\s*)(?:"
    r"(?:init(?:\s+[+-]?\d+)?\s+)?python(?:\s+(?:early|hide|in\s+[A-Za-z_]\w*))*"
    r"|translate\s+[A-Za-z_]\w*\s+python"
    r"|screen\s+[A-Za-z_]\w*.*"
    r"|style\s+[A-Za-z_]\w*.*"
    r"|transform\s+[A-Za-z_]\w*.*"
    r"|layeredimage\s+[A-Za-z_]\w*.*"
    r"|(?:image|show|scene|camera)\s+.*"
    r")\s*:\s*(?:#.*)?$"
)

_RENPY_NON_SPEAKER_KEYWORDS = {
    "if", "elif", "else", "return", "pass", "show", "scene", "hide", "play",
    "stop", "queue", "call", "jump", "define", "default", "image", "label",
    "screen", "style", "transform", "with", "voice", "python", "init", "window",
    "nvl", "menu", "pause", "add", "key", "timer", "text", "textbutton",
    "style_prefix", "color", "font", "background", "foreground", "hover_background",
    "idle_background", "selected_background", "insensitive_background", "tag",
    "action", "hovered", "unhovered", "tooltip", "at", "as", "behind", "onlayer",
    "zorder", "layeredimage", "camera", "use", "has", "viewport", "grid", "side",
}

_SAY_SUFFIX = r'(\s*(?:(?:with\s+\w+|nointeract|id\s+[A-Za-z_]\w*|\([^)]*\))\s*)*(?:#.*)?)$'

LABEL_RE = re.compile(r"^\ufeff?\s*label\s+([A-Za-z_]\w*)\s*:(?:\s*#.*)?$")
_SHOW_SPRITE_RE = re.compile(r"^\ufeff?\s*show\s+([A-Za-z_]\w*(?:\s+[A-Za-z_]\w*)?)\b", re.IGNORECASE)
_HIDE_SPRITE_RE = re.compile(r"^\ufeff?\s*hide\s+([A-Za-z_]\w*(?:\s+[A-Za-z_]\w*)?)\b", re.IGNORECASE)
_SCENE_BG_RE    = re.compile(r"^\ufeff?\s*scene\s+", re.IGNORECASE)
_NON_CHAR_SPRITE_PREFIXES = {
    "bg", "black", "white", "screen", "expression", "text", "image",
    "cg", "ui", "gui", "overlay", "effect", "room", "house", "school", "home",
}

_SPK_TOKEN = r"[^\W\d_]\w*"
DIALOGUE_RE = re.compile(
    rf'^(\s*)({_SPK_TOKEN}(?:\s+{_SPK_TOKEN}){{0,4}})\s+"((?:[^"\\]|\\.)*)"{_SAY_SUFFIX}'
)
DIALOGUE_SQ_RE = re.compile(
    rf"^(\s*)({_SPK_TOKEN}(?:\s+{_SPK_TOKEN}){{0,4}})\s+'((?:[^'\\]|\\.)*)'{_SAY_SUFFIX}"
)

QUOTED_DIALOGUE_RE = re.compile(
    rf'^(\s*)("(?:[^"\\]|\\.)*")\s+"((?:[^"\\]|\\.)*)"{_SAY_SUFFIX}'
)
QUOTED_DIALOGUE_SQ_RE = re.compile(
    rf"^(\s*)('(?:[^'\\]|\\.)*')\s+'((?:[^'\\]|\\.)*)'{_SAY_SUFFIX}"
)
QUOTED_DIALOGUE_MIX1_RE = re.compile(
    r'^(\s*)(\'(?:[^\'\\]|\\.)*\')\s+"((?:[^"\\]|\\.)*)"' + _SAY_SUFFIX
)
QUOTED_DIALOGUE_MIX2_RE = re.compile(
    r'^(\s*)("(?:[^"\\]|\\.)*")\s+\'((?:[^\'\\]|\\.)*)\'' + _SAY_SUFFIX
)

NARRATOR_RE = re.compile(
    rf'^(\s*)"((?:[^"\\]|\\.)*)"{_SAY_SUFFIX}'
)
NARRATOR_SQ_RE = re.compile(
    rf"^(\s*)'((?:[^'\\]|\\.)*)'{_SAY_SUFFIX}"
)

MENU_CHOICE_RE = re.compile(
    r'^(\s*)"((?:[^"\\]|\\.)*)"(\s*(?:if\s+.+?)?\s*:\s*(?:#.*)?)$'
)
MENU_CHOICE_SQ_RE = re.compile(
    r"^(\s*)'((?:[^'\\]|\\.)*)'(\s*(?:if\s+.+?)?\s*:\s*(?:#.*)?)$"
)

_TRIPLE_QUOTE_OPEN_RE = re.compile(
    rf'^(\s*)(?:(?:{_SPK_TOKEN}(?:\s+{_SPK_TOKEN}){{0,4}}|"(?:[^"\\]|\\.)*")\s+)?("""|\'\'\')'
)

_VOCATIVE_LEAD = (
    r"(?:^|[.,!?\-]\s+"
    r"|\b(?:and|aur|or|but|so|well|wait|ruko|yes|haan|no|nahi|okay|ok|oh|arre|yo|"
    r"hey|hi+|hello|afternoon|morning|evening|thanks|shukriya|sorry|please|listen|suno|"
    r"come\s+on|c['']mon)[,!]?\s+)"
)
_VOCATIVE_TITLE = r"(?:(?:aunt(?:ie|y)?|miss|ms\.?|mrs\.?|mr\.?|dr\.?|sis(?:ter)?|bro(?:ther)?)\s+)?"
_VOCATIVE_RE = re.compile(
    rf"{_VOCATIVE_LEAD}{_VOCATIVE_TITLE}([A-Za-z]+)(?=\s*[,!?.]|\s+(?:and|aur)\s+[A-Za-z]+|$)",
    re.IGNORECASE,
)

_PAIRED_VOCATIVE_RE = re.compile(
    r"\b([A-Za-z]+)\s+(?:and|aur)\s+([A-Za-z]+)\b",
    re.IGNORECASE,
)

_BOSS_VOCATIVE_RE = re.compile(r"(?:^|[,!?]\s*)boss(?:\s*[,!?.]|$)", re.IGNORECASE)

# Used to detect relation/kinship-only deltas between patch.rpy and else: lines
_RELATION_TOKEN_RE = re.compile(
    r"\b(?:mom|mother|mum|mummy|mama|dad|father|papa|daddy|"
    r"sister|sis|brother|bro|aunt|auntie|aunty|uncle|nephew|niece|cousin|"
    r"son|daughter|landlady|landlord|tenant|boss|employee|friend|partner|wife|husband)\b",
    re.IGNORECASE,
)


def is_inner_monologue(text: str) -> bool:
    s = (text or "").strip()
    return len(s) >= 4 and s.startswith("(") and s.endswith(")")


def has_translatable(s: str) -> bool:
    if s is None or s == "" or is_asset_or_path(s):
        return False
    return len(s.strip()) >= 1


def _make_slot_key(rel_path: str, occ_idx: int, kind: str, speaker_raw: str | None, en: str) -> str:
    raw = f"{rel_path}|{occ_idx}|{kind}|{speaker_raw or 'narrator'}|{en.strip()}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:20]


def _make_batch_uid(slot_key: str, speaker_raw: str | None) -> str:
    spk_tag = re.sub(r"[^A-Za-z0-9]", "", (speaker_raw or "NARR").upper())[:8] or "NARR"
    return f"S{slot_key[:6].upper()}_{spk_tag}"


def _infer_quoted_speaker(spk_literal: str) -> str | None:
    norm = normalize_speaker_name(spk_literal)
    if not norm:
        return None
    if norm in get_speaker_role_map():
        return norm
    voc_map = get_vocative_name_map()
    if norm in voc_map:
        return voc_map[norm]
    return None


def collect_scene_speakers(items: list[dict], idx: int) -> list[str]:
    scene_label = items[idx].get("scene_label")
    found = []
    for j in range(max(0, idx - 8), min(len(items), idx + 9)):
        other = items[j]
        if scene_label and other.get("scene_label") != scene_label:
            continue
        osp = (other.get("speaker") or "").lower()
        if osp and osp not in MC_SPEAKERS and osp != "extend":
            norm = canonical_character_id(osp)
            if norm not in ("unknown", "") and norm not in found:
                found.append(norm)
    return found


_THIRD_PERSON_BEFORE_NAME_RE = re.compile(
    r"(?:\b(?:between|with|about|of|from|for|than|like|front\s+of|met|meet|see|seeing|told|telling|called|calling|landlord|landlady|boss|teacher|therapist|friend|sister|wife|husband|partner|apne\s+landlord|apni\s+landlady|meri\s+landlady|mere\s+landlord)[, ]+)$",
    re.IGNORECASE,
)
_THIRD_PERSON_AFTER_NAME_RE = re.compile(
    r"^(?:['']s\b|\s+(?:ke\s+(?:saamne|samne|saath|sath|liye|baare|bare|paas|ghar|room|office|beech)|ki\s+|ka\s+|ne\s+|ko\s+|se\s+(?:milne|baat|pucho|poochho|puch|mile|mili|mila)|is\s+|was\s+|has\s+|had\s+|will\s+|would\s+|did\s+|does\s+|(?:aur|and)\s+[A-Za-z]+\s+(?:ke\s+liye|ne\b|ko\b|ki\b|ka\b|ke\b)))",
    re.IGNORECASE,
)
_GREETING_LEAD_BEFORE_NAME_RE = re.compile(
    r"(?:^|[.!?]\s+|\b(?:hi+|hey+|hello|good\s+(?:morning|afternoon|evening|night)|goodnight|morning|afternoon|evening|thanks|thank\s+you|shukriya|sorry|please|wait|ruko|listen|suno|yo|cheers|bye|goodbye)[,!]?\s+)$",
    re.IGNORECASE,
)
_ELLIPSIS_LIST_RE = re.compile(r"(?:[A-Za-z]+\s*\.{3,}\s*){2,}")


def _resolve_sprite_char(token_phrase: str) -> str | None:
    toks = (token_phrase or "").strip().lower().split()
    if not toks or toks[0] in _NON_CHAR_SPRITE_PREFIXES:
        return None
    alias_map = get_speaker_alias_map()
    role_map = get_speaker_role_map()
    for k in (min(2, len(toks)), 1):
        cand = " ".join(toks[:k])
        if cand in alias_map:
            return canonical_character_id(alias_map[cand])
        if cand in role_map:
            return canonical_character_id(cand)
    return None


def _expand_text_for_vocative(text: str, speaker_norm: str) -> str:
    resolved, _ = resolve_canonical_placeholders(text or "", speaker=speaker_norm, allow_player_subst=False)
    return strip_renpy_tags(resolved)


def _extract_mentioned_characters(text: str, speaker_norm: str) -> list[str]:
    """Return all canonical character IDs referenced anywhere in text (names or [X_name] placeholders)."""
    found: list[str] = []
    role_map = get_speaker_role_map()
    voc_map = get_vocative_name_map()
    for bm in re.finditer(r"\[([A-Za-z_][A-Za-z0-9_]*)\]", text or ""):
        cand_v = normalize_speaker_name(f"[{bm.group(1)}]")
        if cand_v and cand_v in role_map:
            cid = canonical_character_id(cand_v)
            if cid != speaker_norm and cid not in found:
                found.append(cid)
    clean = _expand_text_for_vocative(text, speaker_norm)
    for tok in re.findall(r"[A-Za-z]+", clean):
        low = tok.lower()
        cand = voc_map.get(low)
        if cand and cand != speaker_norm and cand not in found:
            found.append(cand)
    return found


def _extract_vocative_targets(text: str, speaker_norm: str) -> list[str]:
    """Extract directly addressed characters, prioritizing genuine vocatives over 3rd-person mentions."""
    clean = _expand_text_for_vocative(text, speaker_norm)
    if _ELLIPSIS_LIST_RE.search(clean) and re.search(r"\bcontacts\b", clean, re.I):
        return []

    voc_map = get_vocative_name_map()
    direct_vocs: list[str] = []
    fallback_vocs: list[str] = []

    for m in _VOCATIVE_RE.finditer(clean):
        tok = m.group(1).lower()
        cand = voc_map.get(tok)
        if not cand or cand == speaker_norm:
            continue
        before = clean[:m.start(1)]
        after = clean[m.end(1):]
        if _THIRD_PERSON_AFTER_NAME_RE.match(after) or _THIRD_PERSON_BEFORE_NAME_RE.search(before):
            continue
        if re.match(r"^\s*\.{3,}", after) and _ELLIPSIS_LIST_RE.search(clean):
            continue
        is_greeting = bool(_GREETING_LEAD_BEFORE_NAME_RE.search(before))
        is_end_voc = bool(re.search(r",\s*$", before) and re.match(r"^\s*(?:[.!?]+|\)?\s*$)", after))
        is_start_voc = bool(re.match(r"^\s*\(?\s*$", before) and re.match(r"^\s*[,!?]", after))
        if is_greeting or is_end_voc or is_start_voc:
            if cand not in direct_vocs:
                direct_vocs.append(cand)
        else:
            if cand not in fallback_vocs:
                fallback_vocs.append(cand)

    for pm in _PAIRED_VOCATIVE_RE.finditer(clean):
        after_p = clean[pm.end():]
        before_p = clean[:pm.start()]
        if _THIRD_PERSON_AFTER_NAME_RE.match(after_p) or _THIRD_PERSON_BEFORE_NAME_RE.search(before_p):
            continue
        c1 = voc_map.get(pm.group(1).lower())
        c2 = voc_map.get(pm.group(2).lower())
        if c1 and c2 and c1 != speaker_norm and c2 != speaker_norm:
            if re.match(r"^\s*[,!?]", after_p) or _GREETING_LEAD_BEFORE_NAME_RE.search(before_p) or re.match(r"^\s*$", before_p):
                for c in (c1, c2):
                    if c not in direct_vocs:
                        direct_vocs.append(c)

    if _BOSS_VOCATIVE_RE.search(clean):
        role_map = get_speaker_role_map()
        boss_id = next((cid for cid, meta in role_map.items() if "boss" in str(meta.get("role", "")).lower()), None)
        if boss_id and boss_id != speaker_norm and boss_id not in direct_vocs:
            direct_vocs.append(boss_id)

    if re.search(r"\b(?:ya|or)\s+(?:(?:tum|aap)\s+(?:sabhi|sab|dono|mein\s+se)|(?:any|all)\s+of\s+you)\b", clean, re.IGNORECASE):
        return []
    if direct_vocs:
        return direct_vocs
    return fallback_vocs


def _line_vocatively_addresses(text: str, target_norm: str) -> bool:
    if not text or not target_norm:
        return False
    voc_map = get_vocative_name_map()
    clean = _expand_text_for_vocative(text, "")
    for m in _VOCATIVE_RE.finditer(clean):
        before = clean[:m.start(1)]
        after = clean[m.end(1):]
        if _THIRD_PERSON_AFTER_NAME_RE.match(after) or _THIRD_PERSON_BEFORE_NAME_RE.search(before):
            continue
        tok_low = m.group(1).lower()
        cand = voc_map.get(tok_low)
        if cand == target_norm or tok_low == target_norm:
            return True
    return False


def _nearest_scene_partner(items: list[dict], idx: int, speaker: str, scene_label: str | None) -> str | None:
    for dist in range(1, 7):
        for step in (-dist, dist):
            j = idx + step
            if 0 <= j < len(items):
                other = items[j]
                if scene_label and other.get("scene_label") != scene_label:
                    continue
                if other.get("kind") == "menu_choice":
                    continue
                osp = (other.get("speaker") or "").lower()
                if not osp or osp == speaker:
                    continue
                norm_osp = canonical_character_id(osp)
                if norm_osp not in ("unknown", "", "mc"):
                    return norm_osp
    return None


def infer_addressee(items: list[dict], idx: int) -> tuple[str, list[str]]:
    """Return (primary_addressee, multi_addressees_list)."""
    it = items[idx]
    speaker = (it.get("speaker") or "").lower()
    norm_spk = canonical_character_id(speaker) if speaker else ""
    text = it.get("en", "")
    scene_label = it.get("scene_label")

    if it.get("kind") == "menu_choice":
        vocs_m = _extract_vocative_targets(text, "mc")
        if vocs_m:
            return vocs_m[0], (vocs_m if len(vocs_m) > 1 else [])
        partner = _nearest_scene_partner(items, idx, "mc", scene_label)
        clean_exp = _expand_text_for_vocative(text, "mc")
        if partner and re.search(
            r"\b(?:with|about|for|from)\s+[A-Z][a-z]+\b"
            r"|\b[A-Z][a-z]+\s+ke\s+(?:saath|sath|baare|bare|beech)\b"
            r"|[Bb]etween\s+you\s+and\s+[A-Z][a-z]+",
            clean_exp,
        ):
            return partner, []
        found_m = _extract_mentioned_characters(text, "mc")
        if found_m:
            return found_m[0], []
        return (partner or "unknown"), []

    if speaker and is_inner_monologue(text):
        has_player_voc = bool(re.search(r"(?:^|[,!?]\s*|\bhey\s+)\[player_name\]|\[player_name\]\s*[,!?]", text, re.I))
        if has_player_voc and speaker not in MC_SPEAKERS:
            return "mc", []
        vocs = _extract_vocative_targets(text, norm_spk)
        if vocs:
            return vocs[0], (vocs if len(vocs) > 1 else [])
        return norm_spk, []

    if speaker not in MC_SPEAKERS and re.search(r"\[player_name\]", text, re.IGNORECASE):
        if re.search(r"(?:^|[,!?]\s*|\bhey\s+|\bhi+\s+|\byo\s+|\bafternoon,?\s+|\bmorning,?\s+)\[player_name\]|\[player_name\]\s*[,!?]", text, re.IGNORECASE):
            return "mc", []

    vocs = _extract_vocative_targets(text, norm_spk)
    if vocs:
        return vocs[0], (vocs if len(vocs) > 1 else [])

    role_info = speaker_role_for(speaker)
    prefers_mc = bool(speaker and speaker not in MC_SPEAKERS and role_info.get("addresses_mc", True))

    nearest_non_mc: tuple[int, str, str] | None = None
    nearest_mc_dist: int | None = None

    for dist in range(1, 7):
        mc_at_dist = False
        non_mc_at_dist: tuple[str, str] | None = None
        for step in (-dist, dist):
            j = idx + step
            if 0 <= j < len(items):
                other = items[j]
                if scene_label and other.get("scene_label") != scene_label:
                    continue
                if other.get("kind") == "menu_choice":
                    continue
                osp = (other.get("speaker") or "").lower()
                if not osp or osp == speaker:
                    continue
                otxt = other.get("en", "").strip()
                if otxt.startswith("(") and otxt.endswith(")"):
                    continue
                norm_osp = canonical_character_id(osp)
                if norm_osp in MC_SPEAKERS:
                    mc_at_dist = True
                    if nearest_mc_dist is None:
                        nearest_mc_dist = dist
                elif non_mc_at_dist is None and norm_osp != "unknown":
                    non_mc_at_dist = (norm_osp, otxt)
        if prefers_mc and mc_at_dist:
            if nearest_non_mc is not None and _line_vocatively_addresses(nearest_non_mc[2], norm_spk):
                return nearest_non_mc[1], []
            return "mc", []
        if nearest_non_mc is None and non_mc_at_dist is not None:
            nearest_non_mc = (dist, non_mc_at_dist[0], non_mc_at_dist[1])
            if not prefers_mc or _line_vocatively_addresses(non_mc_at_dist[1], norm_spk):
                return non_mc_at_dist[0], []

    if nearest_non_mc is not None:
        _, n_osp, n_txt = nearest_non_mc
        if prefers_mc:
            if re.search(r"\[player_name\]", n_txt, re.I) and not _line_vocatively_addresses(n_txt, norm_spk):
                return "mc", []
            if nearest_mc_dist is not None and nearest_mc_dist <= 3 and not _line_vocatively_addresses(n_txt, norm_spk):
                return "mc", []
        return n_osp, []

    return ("mc" if speaker and speaker not in MC_SPEAKERS else "unknown"), []


def _classify_branch_pair_delta(text_a: str, text_b: str) -> str:
    """Classify difference between paired patch.rpy and else: lines (Rule 4 smart_branch_diff):
    - 'identical': exact same source line -> translate once and reuse across both branches
    - 'relation_delta': differs only by relationship/kinship/name tokens (e.g. 'Mom' vs 'Aunt')
    - 'independent': structurally or semantically distinct lines
    """
    a = (text_a or "").strip()
    b = (text_b or "").strip()
    if a == b:
        return "identical"
    a_norm = _RELATION_TOKEN_RE.sub("<REL>", a).lower()
    b_norm = _RELATION_TOKEN_RE.sub("<REL>", b).lower()
    a_norm = re.sub(r"\s+", " ", a_norm).strip()
    b_norm = re.sub(r"\s+", " ", b_norm).strip()
    if a_norm == b_norm:
        return "relation_delta"
    return "independent"


def apply_smart_branch_diff(items: list[dict], branch_policy: str = "smart_diff") -> None:
    """Rule 4 — Smart patch.rpy vs. else: Diff & Quota-Saving Translation:
    Never overwrites or mirrors one branch onto another. Both branches stay structurally intact.
    - Identical (speaker, addressee, source_text) lines across branches: sets `branch_dedup_source_slot`
      so the line is translated ONCE and reused via line cache across both branches.
    - Relation/name-only deltas (e.g., 'Mom' vs. 'Aunt'): tags `branch_diff_kind='relation_delta'` and
      attaches sibling phrasing as untrusted reference hint (`clean_branch_hint`) so each branch is
      translated accurately in place.
    - Structurally/semantically different lines: tags `branch_diff_kind='independent'` and translates
      both independently in place.
    """
    for it in items:
        it["branch_dedup_source_slot"] = ""
        it["branch_diff_kind"] = "main" if it.get("branch_tag", "main") == "main" else "independent"
        it["clean_branch_hint"] = ""

    if branch_policy == "independent":
        return

    by_pair_branch_spk: dict[tuple[int, str, str], list[dict]] = {}
    for it in items:
        pid = it.get("branch_pair_id", 0)
        btag = it.get("branch_tag", "main")
        if pid > 0 and btag in ("patch_branch", "else_branch"):
            spk_norm = canonical_character_id(it.get("speaker")) if it.get("speaker") else "narrator"
            by_pair_branch_spk.setdefault((pid, btag, spk_norm), []).append(it)

    pair_ids = sorted({k[0] for k in by_pair_branch_spk})
    for pid in pair_ids:
        speakers_in_pair = sorted({k[2] for k in by_pair_branch_spk if k[0] == pid})
        for spk_norm in speakers_in_pair:
            patch_list = by_pair_branch_spk.get((pid, "patch_branch", spk_norm), [])
            else_list = by_pair_branch_spk.get((pid, "else_branch", spk_norm), [])
            if not patch_list or not else_list:
                continue

            # 1. Exact (speaker, addressee, source_text) deduplication across branches
            unmatched_else = list(else_list)
            for p_it in patch_list:
                p_key = (
                    canonical_character_id(p_it.get("speaker")) if p_it.get("speaker") else "narrator",
                    canonical_character_id(p_it.get("addressee", "unknown")),
                    p_it["orig_en"].strip(),
                )
                match_idx = None
                for idx_e, e_it in enumerate(unmatched_else):
                    e_key = (
                        canonical_character_id(e_it.get("speaker")) if e_it.get("speaker") else "narrator",
                        canonical_character_id(e_it.get("addressee", "unknown")),
                        e_it["orig_en"].strip(),
                    )
                    if p_key == e_key:
                        match_idx = idx_e
                        break
                if match_idx is not None:
                    e_it = unmatched_else.pop(match_idx)
                    p_it["branch_diff_kind"] = "identical"
                    e_it["branch_diff_kind"] = "identical"
                    e_it["branch_dedup_source_slot"] = p_it["slot_key"]

            # 2. Positional pairing on remaining lines to tag relation_delta vs independent
            rem_patch = [p for p in patch_list if not p["branch_dedup_source_slot"] and p["branch_diff_kind"] != "identical"]
            for p_it, e_it in zip(rem_patch, unmatched_else):
                delta_kind = _classify_branch_pair_delta(p_it["orig_en"], e_it["orig_en"])
                p_it["branch_diff_kind"] = delta_kind
                e_it["branch_diff_kind"] = delta_kind
                if delta_kind == "relation_delta":
                    p_it["clean_branch_hint"] = e_it["orig_en"]
                    e_it["clean_branch_hint"] = p_it["orig_en"]


def extract_items(text: str, rel_path: str = "") -> list[dict]:
    lines = text.split("\n")
    items: list[dict] = []
    in_menu, menu_indent = False, -1
    skip_block_indent: int | None = None
    in_triple_quote: str | None = None
    current_label = None
    shown_sprites: list[str] = []
    patch_branch_indent = None
    patch_inverted = False
    branch_tag = "main"
    branch_pair_id = 0
    occ_counter: dict[tuple, int] = {}

    for i, raw in enumerate(lines):
        raw_clean = raw.lstrip("\ufeff") if i == 0 else raw
        stripped = raw_clean.lstrip()
        if not stripped:
            continue

        if in_triple_quote is not None:
            if in_triple_quote in raw_clean:
                in_triple_quote = None
            continue

        indent = len(raw_clean) - len(stripped)

        if skip_block_indent is not None:
            if not stripped.startswith("#") and indent <= skip_block_indent:
                skip_block_indent = None
            else:
                continue

        sbm = _SKIP_BLOCK_HEADER_RE.match(raw_clean)
        if sbm:
            skip_block_indent = len(sbm.group(1))
            continue

        lm = LABEL_RE.match(raw_clean)
        if lm:
            current_label = lm.group(1)
            shown_sprites = []
            patch_branch_indent = None
            patch_inverted = False
            branch_tag = "main"
            continue

        if _SCENE_BG_RE.match(raw_clean):
            shown_sprites = []
        else:
            sm_show = _SHOW_SPRITE_RE.match(raw_clean)
            if sm_show:
                ch = _resolve_sprite_char(sm_show.group(1))
                if ch and ch not in shown_sprites:
                    shown_sprites.append(ch)
            else:
                sm_hide = _HIDE_SPRITE_RE.match(raw_clean)
                if sm_hide:
                    ch = _resolve_sprite_char(sm_hide.group(1))
                    if ch and ch in shown_sprites:
                        shown_sprites.remove(ch)

        pm = PATCH_IF_RE.match(raw_clean)
        if pm:
            patch_branch_indent = len(pm.group(1))
            patch_inverted = bool(pm.group(2))
            branch_tag = "else_branch" if patch_inverted else "patch_branch"
            branch_pair_id += 1
            continue
        em = ELSE_LINE_RE.match(raw_clean)
        if em and patch_branch_indent is not None and len(em.group(1)) == patch_branch_indent:
            branch_tag = "patch_branch" if patch_inverted else "else_branch"
            continue
        elif_m = re.match(r"^(\s*)elif\s+", raw_clean)
        if elif_m and patch_branch_indent is not None and len(elif_m.group(1)) == patch_branch_indent:
            branch_tag = "elif_other"
            continue
        if patch_branch_indent is not None and not stripped.startswith("#") and indent <= patch_branch_indent:
            patch_branch_indent = None
            patch_inverted = False
            branch_tag = "main"

        mh = re.match(r"^(\s*)menu\s*:(?:\s*#.*)?$", raw_clean)
        if mh:
            in_menu, menu_indent = True, len(mh.group(1))
            continue
        if in_menu and indent <= menu_indent and not stripped.startswith(('"', "'")):
            in_menu = False

        if SKIP_LINE_RE.match(raw_clean) or re.match(r"^\s*[A-Za-z_]\w*\s*=", raw_clean):
            continue

        tqm = _TRIPLE_QUOTE_OPEN_RE.match(raw_clean)
        if tqm:
            delim = tqm.group(2)
            rest_after_open = raw_clean[tqm.end():]
            config.log(f"! [SKIPPED_TRIPLE_QUOTE] {rel_path or '<mem>'} line {i+1}: {stripped[:72]}")
            if delim not in rest_after_open:
                in_triple_quote = delim
            continue

        cur_pair_id = branch_pair_id if branch_tag != "main" else 0

        # Menu choices
        matched_m = False
        for m_re, qchar in ((MENU_CHOICE_RE, '"'), (MENU_CHOICE_SQ_RE, "'")):
            mm = m_re.match(raw_clean)
            if mm and has_translatable(mm.group(2)):
                en = mm.group(2)
                sig = ("menu_choice", None, en)
                occ = occ_counter.get(sig, 0); occ_counter[sig] = occ + 1
                skey = _make_slot_key(rel_path, occ, "menu_choice", None, en)
                items.append({
                    "id": len(items), "slot_key": skey, "uid": _make_batch_uid(skey, "MC"),
                    "line": i, "kind": "menu_choice", "en": en, "orig_en": en,
                    "indent": mm.group(1), "suffix": mm.group(3), "quote_char": qchar,
                    "speaker": "mc", "speaker_raw": None,
                    "scene_label": current_label, "branch_tag": branch_tag, "branch_pair_id": cur_pair_id,
                    "shown_sprites": list(shown_sprites),
                })
                matched_m = True
                break
        if matched_m:
            continue

        # Ad-hoc quoted speakers: "Stranger" "Hey!" / "Saleswoman" "Hi!"
        matched_q = False
        for q_re, qchar in ((QUOTED_DIALOGUE_RE, '"'), (QUOTED_DIALOGUE_SQ_RE, "'"), (QUOTED_DIALOGUE_MIX1_RE, '"'), (QUOTED_DIALOGUE_MIX2_RE, "'")):
            qm = q_re.match(raw_clean)
            if qm and has_translatable(qm.group(3)):
                spk_full = qm.group(2)
                spk_base = _infer_quoted_speaker(spk_full)
                en = qm.group(3)
                sig = ("dialogue", spk_full, en)
                occ = occ_counter.get(sig, 0); occ_counter[sig] = occ + 1
                skey = _make_slot_key(rel_path, occ, "dialogue", spk_full, en)
                items.append({
                    "id": len(items), "slot_key": skey, "uid": _make_batch_uid(skey, spk_base or spk_full),
                    "line": i, "kind": "dialogue", "en": en, "orig_en": en,
                    "indent": qm.group(1), "suffix": qm.group(4), "quote_char": qchar,
                    "speaker": spk_base, "speaker_raw": spk_full,
                    "scene_label": current_label, "branch_tag": branch_tag, "branch_pair_id": cur_pair_id,
                    "shown_sprites": list(shown_sprites),
                })
                matched_q = True
                break
        if matched_q:
            continue

        # Standard dialogue lines
        matched_d = False
        for d_re, qchar in ((DIALOGUE_RE, '"'), (DIALOGUE_SQ_RE, "'")):
            dm = d_re.match(raw_clean)
            if dm and has_translatable(dm.group(3)):
                spk_full = dm.group(2)
                first_tok = spk_full.split()[0].lower()
                if first_tok in _RENPY_NON_SPEAKER_KEYWORDS:
                    matched_d = True
                    break
                spk_base = normalize_speaker_name(spk_full)
                en = dm.group(3)
                sig = ("dialogue", spk_full, en)
                occ = occ_counter.get(sig, 0); occ_counter[sig] = occ + 1
                skey = _make_slot_key(rel_path, occ, "dialogue", spk_full, en)
                items.append({
                    "id": len(items), "slot_key": skey, "uid": _make_batch_uid(skey, spk_base),
                    "line": i, "kind": "dialogue", "en": en, "orig_en": en,
                    "indent": dm.group(1), "suffix": dm.group(4), "quote_char": qchar,
                    "speaker": spk_base, "speaker_raw": spk_full,
                    "is_extend": (spk_base == "extend"),
                    "scene_label": current_label, "branch_tag": branch_tag, "branch_pair_id": cur_pair_id,
                    "shown_sprites": list(shown_sprites),
                })
                matched_d = True
                break
        if matched_d:
            continue

        # Narrator lines
        for n_re, qchar in ((NARRATOR_RE, '"'), (NARRATOR_SQ_RE, "'")):
            nm = n_re.match(raw_clean)
            if nm and has_translatable(nm.group(2)):
                en = nm.group(2)
                sig = ("narrator", None, en)
                occ = occ_counter.get(sig, 0); occ_counter[sig] = occ + 1
                skey = _make_slot_key(rel_path, occ, "narrator", None, en)
                items.append({
                    "id": len(items), "slot_key": skey, "uid": _make_batch_uid(skey, None),
                    "line": i, "kind": "narrator", "en": en, "orig_en": en,
                    "indent": nm.group(1), "suffix": nm.group(3), "quote_char": qchar,
                    "speaker": None, "speaker_raw": None,
                    "scene_label": current_label, "branch_tag": branch_tag, "branch_pair_id": cur_pair_id,
                    "shown_sprites": list(shown_sprites),
                })
                break

    # Inherit speaker for Ren'Py `extend` continuations
    for idx, it in enumerate(items):
        if it.get("is_extend") or it.get("speaker") == "extend":
            inherited = None
            for prev_i in range(idx - 1, -1, -1):
                prev = items[prev_i]
                if it.get("scene_label") and prev.get("scene_label") != it.get("scene_label"):
                    break
                if prev.get("kind") == "narrator":
                    inherited = None
                    break
                if prev.get("kind") == "dialogue":
                    if prev.get("is_extend"):
                        inherited = prev.get("speaker")
                        break
                    if prev.get("speaker") != "extend":
                        inherited = prev.get("speaker")
                        break
            it["speaker"] = inherited

    # Populate addressee, multi_addressees, scene_speakers, gender & self-talk
    for idx, it in enumerate(items):
        if it.get("is_extend") and idx > 0:
            prev = items[idx - 1]
            same_scene = (not it.get("scene_label")) or (prev.get("scene_label") == it.get("scene_label"))
            if same_scene:
                addr, multi_a = prev.get("addressee", "unknown"), list(prev.get("multi_addressees") or [])
            else:
                addr, multi_a = infer_addressee(items, idx)
        else:
            addr, multi_a = infer_addressee(items, idx)
        it["addressee"] = addr
        it["multi_addressees"] = multi_a
        sc_spks = collect_scene_speakers(items, idx)
        present = list(sc_spks)
        for sp_vis in (it.get("shown_sprites") or []):
            if sp_vis not in ("mc", "unknown", "") and sp_vis not in present:
                present.append(sp_vis)
        it["scene_speakers"] = sc_spks
        it["present_speakers"] = present
        spk_for_m = canonical_character_id(it.get("speaker")) if it.get("speaker") else "narrator"
        mentioned = _extract_mentioned_characters(it["orig_en"], spk_for_m)
        it["mentioned_characters"] = mentioned
        present_all = set(present) | ({spk_for_m} if spk_for_m not in ("narrator", "unknown", "") else set())
        if addr not in ("unknown", ""):
            present_all.add(canonical_character_id(addr))
        it["absent_mentioned"] = [c for c in mentioned if c not in present_all]
        win_txt = " ".join(
            items[j]["orig_en"]
            for j in range(max(0, idx - 6), min(len(items), idx + 7))
            if (not it.get("scene_label")) or items[j].get("scene_label") == it.get("scene_label")
        )
        it["is_intimacy_scene"] = is_intimacy_context(
            text=it["orig_en"],
            rel_path=rel_path,
            scene_label=it.get("scene_label") or "",
            context_window=win_txt,
        )

        spk = (it.get("speaker") or "").lower()
        norm_spk = canonical_character_id(spk) if spk else ""
        it["speaker_gender"] = speaker_role_for(spk)["gender"] if spk else "narrator"
        it["addressee_gender"] = speaker_role_for(addr)["gender"] if addr not in ("unknown", "") else "unknown"
        it["is_self_talk"] = bool(spk and is_inner_monologue(it["orig_en"]) and addr == norm_spk)
        it["canonical_rewrite_required"] = False

    # Rule 4: Smart patch.rpy vs. else: diffing (dedup identical lines, translate deltas in place)
    prof = getattr(config, "ACTIVE_PROFILE", None)
    policy = prof.branch_policy if prof is not None else "smart_diff"
    apply_smart_branch_diff(items, branch_policy=policy)

    return items
