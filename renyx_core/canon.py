"""Tier 0: Profile-driven character registry, gender/register rules, homoglyph-safe alias normalization,
and generic scene/placeholder helpers.
[ZAYNIX Engine v3.0.0 — Multi-Game Localization Pipeline]
"""
import re
import unicodedata
from . import config

# Homoglyph confusable table for speaker & alias normalization (Cyrillic / Greek -> Latin)
_HOMOGLYPH_TABLE = str.maketrans({
    "\u0405": "S", "\u0455": "s",  # Cyrillic Dze
    "\u0410": "A", "\u0430": "a",
    "\u0412": "B", "\u0432": "b",
    "\u0421": "C", "\u0441": "c",
    "\u0415": "E", "\u0435": "e",
    "\u041d": "H", "\u043d": "h",
    "\u0406": "I", "\u0456": "i",
    "\u0408": "J", "\u0458": "j",
    "\u041a": "K", "\u043a": "k",
    "\u041c": "M", "\u043c": "m",
    "\u041e": "O", "\u043e": "o",
    "\u0420": "P", "\u0440": "p",
    "\u0422": "T", "\u0442": "t",
    "\u0425": "X", "\u0445": "x",
    "\u0423": "Y", "\u0443": "y",
    "\u0391": "A", "\u03b1": "a",
    "\u0395": "E", "\u03b5": "e",
    "\u039f": "O", "\u03bf": "o",
})
_INVIS_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2060\ufeff]")

MC_SPEAKERS = {"mc"}


def _active_cfg() -> dict:
    prof = getattr(config, "ACTIVE_PROFILE", None)
    return prof.config if prof is not None else {}


def get_speaker_role_map() -> dict[str, dict]:
    chars = _active_cfg().get("characters") or {}
    out = {str(k).strip().lower(): dict(v) for k, v in chars.items()}
    prof = getattr(config, "ACTIVE_PROFILE", None)
    default_mc_gender = prof.mc_gender if prof is not None else "unknown"
    if "mc" not in out:
        out["mc"] = {
            "role": "protagonist",
            "gender": default_mc_gender,
            "register": "peer",
            "addresses_mc": False,
            "mc_register_to": "self",
            "calls_mc": "[player_name]",
            "notes": "",
        }
    return out


def get_speaker_alias_map() -> dict[str, str]:
    aliases = _active_cfg().get("character_aliases") or {}
    out = {str(k).strip().lower(): str(v).strip().lower() for k, v in aliases.items()}
    out.setdefault("player", "mc")
    return out


def get_female_speakers() -> set[str]:
    return {
        k for k, v in get_speaker_role_map().items()
        if str(v.get("gender", "")).lower() == "female"
    }


def get_male_speakers() -> set[str]:
    return {
        k for k, v in get_speaker_role_map().items()
        if str(v.get("gender", "")).lower() == "male"
    }


def get_mc_strict_aap() -> set[str]:
    return {
        k for k, v in get_speaker_role_map().items()
        if str(v.get("mc_register_to", "")).lower() == "aap"
    }


def get_mc_aap_or_tum() -> set[str]:
    return {
        k for k, v in get_speaker_role_map().items()
        if str(v.get("mc_register_to", "")).lower() == "aap_or_tum"
    }


def get_mc_aap_allowed() -> set[str]:
    return get_mc_strict_aap() | get_mc_aap_or_tum()


def get_mc_tu_allowed() -> set[str]:
    return {
        k for k, v in get_speaker_role_map().items()
        if str(v.get("mc_register_to", "")).lower() == "tum_or_tu"
    }


def get_mc_strict_tum() -> set[str]:
    return {
        k for k, v in get_speaker_role_map().items()
        if str(v.get("mc_register_to", "")).lower() == "tum"
    }


def get_vocative_name_map() -> dict[str, str]:
    """Build vocative token -> canonical speaker ID map from active profile characters & aliases."""
    role_map = get_speaker_role_map()
    alias_map = get_speaker_alias_map()
    voc: dict[str, str] = {}
    for cid in role_map:
        if cid not in MC_SPEAKERS and " " not in cid and len(cid) >= 3:
            voc[cid] = cid
    for al, target in alias_map.items():
        if target not in MC_SPEAKERS and " " not in al and len(al) >= 3:
            voc[al] = target
    extra_vocs = _active_cfg().get("vocative_aliases") or {}
    for k, v in extra_vocs.items():
        kl = str(k).strip().lower()
        vl = str(v).strip().lower()
        if kl and vl:
            voc[kl] = vl
    return voc


def get_canonical_placeholder_map() -> dict[str, str]:
    """Return profile-configured `[var_name] -> resolved_string` mappings (never includes player_name)."""
    raw = _active_cfg().get("canonical_placeholders") or {}
    return {
        str(k).strip().lower(): str(v)
        for k, v in raw.items()
        if str(k).strip().lower() not in ("player_name", "mc_name")
    }


def get_player_alias_placeholder_keys() -> set[str]:
    raw = _active_cfg().get("player_alias_placeholders") or []
    return {str(k).strip().lower() for k in raw if str(k).strip()}


def get_all_canonical_placeholder_keys() -> set[str]:
    return set(get_canonical_placeholder_map().keys()) | get_player_alias_placeholder_keys()


_CANON_PLACEHOLDER_RE = re.compile(r"\[([A-Za-z_][A-Za-z0-9_]*)\]")


def resolve_canonical_placeholders(
    text: str,
    speaker: str | None = None,
    allow_player_subst: bool = True,
) -> tuple[str, int]:
    """Resolve profile-configured character name placeholders while preserving `[player_name]` verbatim."""
    if not text or "[" not in text:
        return text, 0
    ph_map = get_canonical_placeholder_map()
    player_alias_keys = get_player_alias_placeholder_keys()
    if not ph_map and not player_alias_keys:
        return text, 0

    c_spk = canonical_character_id(speaker) if speaker else "narrator"
    speaker_overrides = (_active_cfg().get("speaker_placeholder_overrides") or {}).get(c_spk, {})
    speaker_overrides_low = {str(k).strip().lower(): str(v) for k, v in speaker_overrides.items()}
    count = 0

    def _repl(m: re.Match) -> str:
        nonlocal count
        vlow = m.group(1).lower()
        if vlow in ("player_name", "mc_name"):
            return m.group(0)
        if vlow in speaker_overrides_low:
            count += 1
            return speaker_overrides_low[vlow]
        if vlow in player_alias_keys:
            if allow_player_subst:
                count += 1
                return "[player_name]"
            return m.group(0)
        if vlow in ph_map:
            count += 1
            return ph_map[vlow]
        return m.group(0)

    out = _CANON_PLACEHOLDER_RE.sub(_repl, text)
    return out, count


_INTIMACY_CUE_RE = re.compile(
    r"\b(?:"
    r"cock|dick|lund|pussy|chut|clit|boobs|tits|nipples?|ass|gaand|gand|cum|cumming|precum|semen|load|"
    r"fuck(?:ing|ed|s|toy)?|chod(?:na|ne|o|a|i|e|raha|rahi|unga|ungi)?|blowjob|handjob|boobjob|titjob|"
    r"footjob|deepthroat|doggy|threesome|cowgirl|dildo|vibrator|orgasm|climax|horny|nangi|nanga|naked|nude|"
    r"panties|lingerie|lacy|cleavage|leash|blindfold|choking|spank(?:ing)?|stroke|stroking|finger(?:ing)?|"
    r"suck(?:ing|ed)?|chus(?:na|ne|o|raha|rahi)?|lick(?:ing|ed)?|chaat(?:na|ne|o|raha|rahi)?|"
    r"masturbat\w*|ejaculat\w*|penetrat\w*|ravage|shlurp|moan(?:ing|s)?|bed\s+mein|intimacy|roleplay|"
    r"goodnight\s+mommy|kiss(?:ing|ed)?|make\s+love|seduce|strip(?:ping)?|undress|turned\s+on|geeli"
    r")\b",
    re.IGNORECASE,
)
_INTIMACY_PATH_LABEL_RE = re.compile(
    r"(?:horny_call|sex_shop|_hc\b|_ns\d|_ns_|_es[345]|_s[69]\b|swim_s3|mas[56789]|nsfw|blowjob|handjob|sex|threesome)",
    re.IGNORECASE,
)


def is_intimacy_context(text: str = "", rel_path: str = "", scene_label: str = "", context_window: str = "") -> bool:
    """Detect whether a dialogue line belongs to an intimacy/sexual/roleplay scene."""
    if text and _INTIMACY_CUE_RE.search(text):
        return True
    if context_window and _INTIMACY_CUE_RE.search(context_window):
        return True
    meta = f"{rel_path or ''} {scene_label or ''}"
    if meta.strip() and _INTIMACY_PATH_LABEL_RE.search(meta):
        return True
    return False


def normalize_speaker_name(raw_name: str | None) -> str | None:
    """Normalize speaker tag with Unicode NFKC + combining-mark strip + Cyrillic/Greek homoglyph folding,
    dynamic Ren'Py `[X_name]` variable resolution, and longest multi-word prefix lookup.
    """
    if raw_name is None:
        return None
    s = str(raw_name).strip().strip('"').strip("'")
    if not s:
        return None
    s = _INVIS_RE.sub("", s)
    s = unicodedata.normalize("NFD", s)
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = unicodedata.normalize("NFKC", s)
    s = s.translate(_HOMOGLYPH_TABLE)
    low = re.sub(r"\s+", " ", s).strip().lower()

    role_map = get_speaker_role_map()
    alias_map = get_speaker_alias_map()
    var_spk_map = {
        str(k).strip().lower(): str(v).strip().lower()
        for k, v in (_active_cfg().get("dynamic_var_speakers") or {}).items()
    }
    var_spk_map.setdefault("player_name", "mc")
    var_spk_map.setdefault("mc_name", "mc")

    m_var = re.fullmatch(r"\[([a-z_][a-z0-9_]*)\]", low)
    if m_var:
        vkey = m_var.group(1)
        if vkey in var_spk_map:
            return var_spk_map[vkey]
        stripped_v = re.sub(r"_(?:name|title|rel(?:ation)?)$", "", vkey)
        if stripped_v in alias_map:
            return alias_map[stripped_v]
        if stripped_v in role_map:
            return stripped_v

    if low in alias_map:
        return alias_map[low]
    if low in role_map:
        return low

    # Longest multi-word prefix match so Ren'Py expression attributes resolve cleanly
    tokens = low.split()
    for k in range(len(tokens), 0, -1):
        cand = " ".join(tokens[:k])
        if cand in alias_map:
            return alias_map[cand]
        if cand in role_map:
            return cand
    return tokens[0]


def canonical_character_id(name: str | None) -> str:
    """Resolve any speaker/alias variant to its canonical entity ID."""
    norm = normalize_speaker_name(name)
    if not norm:
        return "unknown"
    alias_map = get_speaker_alias_map()
    return alias_map.get(norm, norm)


def speaker_role_for(speaker: str | None) -> dict:
    """Lookup speaker metadata from active profile; unknown/minor speakers default to gender='unknown'."""
    if speaker is None:
        return {
            "role": "narrator",
            "gender": "unknown",
            "register": "narrator",
            "addresses_mc": False,
            "mc_register_to": "none",
            "calls_mc": "[player_name]",
            "notes": "",
        }
    sp = canonical_character_id(speaker)
    role_map = get_speaker_role_map()
    if sp in role_map:
        return role_map[sp]
    prof = getattr(config, "ACTIVE_PROFILE", None)
    if prof is not None:
        return prof.get_character(sp)
    return {
        "role": "unknown",
        "gender": "unknown",
        "register": "peer",
        "addresses_mc": True,
        "mc_register_to": "tum",
        "calls_mc": "[player_name]",
        "notes": "",
    }


def build_character_rule_for(
    spk: str | None,
    addressee: str,
    branch_tag: str,
    present_speakers: list[str] | None = None,
    absent_mentioned: list[str] | None = None,
    is_intimacy: bool = False,
) -> str:
    """Build concise per-line context & profile-driven addressing guidance for LLM payloads."""
    meta_parts = [f"branch={branch_tag}", f"talking_to={addressee}"]
    if present_speakers:
        meta_parts.append(f"present={','.join(present_speakers[:6])}")
    if absent_mentioned:
        meta_parts.append(f"absent_mentioned={','.join(absent_mentioned[:5])}")
    if is_intimacy:
        meta_parts.append("intimacy_scene=true")
    base_branch = "[" + ", ".join(meta_parts) + "] "

    prof = getattr(config, "ACTIVE_PROFILE", None)
    preserve_rels = prof.preserve_source_relationships if prof is not None else True
    rel_note = (
        "Preserve all source relationships faithfully as written."
        if preserve_rels
        else "Enforce active profile relationship overrides."
    )

    if spk is None:
        return base_branch + f"narrator: natural spoken urban Romanized Hinglish. {rel_note}"

    c_spk = canonical_character_id(spk)
    info = speaker_role_for(c_spk)
    gender = info.get("gender", "unknown")
    mc_reg = info.get("mc_register_to", "tum")
    calls_mc = info.get("calls_mc", "[player_name]")
    notes = info.get("notes", "")

    if c_spk in MC_SPEAKERS:
        addr_info = speaker_role_for(addressee) if addressee not in ("unknown", "mc", "") else {}
        addr_reg = addr_info.get("mc_register_to", "tum")
        note_str = f" ({notes})" if notes else ""
        rule = (
            f"MC (role={info.get('role', 'protagonist')}, gender={gender}){note_str}: "
            f"address {addressee} using '{addr_reg}' register "
            f"(no tu/tera/tujhe unless permitted). {rel_note}"
        )
    else:
        note_str = f" ({notes})" if notes else ""
        rule = (
            f"{c_spk} (role={info.get('role', 'character')}, gender={gender}){note_str}: "
            f"address MC as '{calls_mc}' + '{mc_reg}' (follow active profile register; avoid unwanted tu unless permitted); "
            f"MC addresses {c_spk} with '{mc_reg}'. {rel_note}"
        )
    return base_branch + rule
