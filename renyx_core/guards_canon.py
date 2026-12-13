"""Tier 3 (Priority 2): Profile-Driven Relationship, Kinship & Gender-Scoped Lexicon Guard.
- Defaults to zero relationship blocks when `preserve_source_relationships: true` (V3.0 Rule 5).
- Enforces `forbidden_relations`, `forbidden_kinship_terms_to_mc`, and `forbidden_role_phrases`
  ONLY when explicitly configured in the active game profile.
- Reads `global_banned_terms`, `male_only_terms`, and `intimacy_only_terms` dynamically from
  `game_config.json` (overridable or clearable via `[]`), honoring dynamic MC gender (`male`/`female`/`unknown`).
[ZAYNIX Engine v3.0.0 — Multi-Game Localization Pipeline]
"""
import re
from . import config
from .canon import (
    MC_SPEAKERS,
    canonical_character_id,
    get_female_speakers,
    get_male_speakers,
    is_intimacy_context,
    speaker_role_for,
)
from .guards_structural import mask_tags, strip_renpy_tags, unmask_tags

_MC_REF_RE = re.compile(r"\b(?:mc|kiraydar|tenant)\b|\[player_name\]", re.IGNORECASE)


def _active_cfg() -> dict:
    prof = getattr(config, "ACTIVE_PROFILE", None)
    return prof.config if prof is not None else {}


def _preserve_source_relationships() -> bool:
    prof = getattr(config, "ACTIVE_PROFILE", None)
    return prof.preserve_source_relationships if prof is not None else True


def _get_term_list(key: str, default: list[str]) -> list[str]:
    cfg = _active_cfg()
    if key in cfg and cfg[key] is not None:
        return [str(x).strip().lower() for x in cfg[key] if str(x).strip()]
    return list(default)


def _compile_word_alt_re(words: list[str]) -> re.Pattern | None:
    cleaned = [re.escape(w) for w in sorted(set(words), key=len, reverse=True) if w]
    if not cleaned:
        return None
    return re.compile(rf"\b(?:{'|'.join(cleaned)})\b", re.IGNORECASE)


def check_lexicon_locks(
    inner_text: str,
    speaker: str | None,
    addressee: str = "unknown",
    rel_path: str = "",
    is_intimacy: bool = False,
    present_speakers: list[str] | None = None,
    mentioned_characters: list[str] | None = None,
) -> list[str]:
    """Enforce profile-overridable global_banned_terms, male_only_terms, and intimacy_only_terms."""
    flags: list[str] = []
    if not inner_text:
        return flags

    clean = strip_renpy_tags(inner_text)
    clean_low = clean.lower()

    # 1. Global banned terms (default: chuchi, chuchiyan, chunchi; clearable via [])
    global_banned = _get_term_list("global_banned_terms", ["chuchi", "chuchiyan", "chunchi"])
    global_re = _compile_word_alt_re(global_banned)
    if global_re and global_re.search(clean_low):
        flags.append("banned_global_term")

    # 2. Intimacy-only terms (default: mommy; allowed strictly when is_intimacy_scene is True)
    intimacy_terms = _get_term_list("intimacy_only_terms", ["mommy"])
    intimacy_re = _compile_word_alt_re(intimacy_terms)
    if intimacy_re and intimacy_re.search(clean_low):
        in_intimacy = bool(is_intimacy) or is_intimacy_context(text=clean, rel_path=rel_path)
        if not in_intimacy:
            flags.append("intimacy_only_term_outside_intimacy")

    # 3. Male-only terms (default: chhaati; respects dynamic MC gender as well as NPC genders)
    male_only = _get_term_list("male_only_terms", ["chhaati"])
    male_only_re = _compile_word_alt_re(male_only)
    if male_only_re and male_only_re.search(clean_low):
        female_spks = get_female_speakers()
        male_spks = get_male_speakers()
        mc_gender = speaker_role_for("mc").get("gender", "unknown")
        c_spk = canonical_character_id(speaker) if speaker else "narrator"
        c_addr = canonical_character_id(addressee)

        fem_names = [n for n in female_spks if " " not in n]
        male_names = [n for n in male_spks if " " not in n and n not in ("mc",)]
        fem_name_re = re.compile(rf"\b(?:{'|'.join(map(re.escape, fem_names))})\s+ki\s+(?:\w+\s+){{0,2}}$", re.I) if fem_names else None
        male_name_re = re.compile(rf"\b(?:{'|'.join(map(re.escape, male_names))})\s+ki\s+(?:\w+\s+){{0,2}}$", re.I) if male_names else None
        player_poss_re = re.compile(r"\[player_name\]\s+ki\s+(?:\w+\s+){0,2}$", re.I)
        poss_1p_re = re.compile(r"\b(?:meri|apni)\s+(?:\w+\s+){0,2}$", re.I)
        poss_2p_re = re.compile(r"\b(?:tumhari|aapki|teri)\s+(?:\w+\s+){0,2}$", re.I)
        poss_3p_re = re.compile(r"\b(?:uski|iski|unki|inki)\s+(?:\w+\s+){0,2}$", re.I)

        fem_ref = False
        for m in male_only_re.finditer(clean_low):
            pre = clean_low[max(0, m.start() - 36):m.start()]
            if male_name_re and male_name_re.search(pre):
                continue
            if player_poss_re.search(pre):
                if mc_gender == "female":
                    fem_ref = True
                    break
                continue
            if fem_name_re and fem_name_re.search(pre):
                fem_ref = True
                break
            if poss_1p_re.search(pre):
                if c_spk in female_spks:
                    fem_ref = True
                    break
                continue
            if poss_2p_re.search(pre):
                if c_addr in female_spks:
                    fem_ref = True
                    break
                continue
            if poss_3p_re.search(pre):
                ment = {canonical_character_id(x) for x in (mentioned_characters or [])}
                pres = {canonical_character_id(x) for x in (present_speakers or [])}
                non_mc_males = male_spks - {"mc"}
                if (ment & female_spks) and not (ment & non_mc_males):
                    fem_ref = True
                    break
                if (pres & female_spks) and not ((ment | pres) & non_mc_males):
                    fem_ref = True
                    break
                continue
            if c_spk in female_spks and c_addr in female_spks:
                fem_ref = True
                break
            if c_spk in MC_SPEAKERS and c_addr in female_spks:
                fem_ref = True
                break

        if fem_ref:
            flags.append("male_only_term_for_female")

    return flags


def autofix_lexicon_locks(
    inner_text: str,
    speaker: str | None,
    addressee: str = "unknown",
    present_speakers: list[str] | None = None,
    mentioned_characters: list[str] | None = None,
) -> tuple[str, bool]:
    """Deterministically heal default banned chuchi variants -> boobs and female chhaati -> chest/boobs
    when active in the current profile.
    """
    flags = check_lexicon_locks(
        inner_text, speaker, addressee,
        present_speakers=present_speakers,
        mentioned_characters=mentioned_characters,
    )
    if not flags:
        return inner_text, False

    res, br, bc = mask_tags(inner_text)
    global_banned = set(_get_term_list("global_banned_terms", ["chuchi", "chuchiyan", "chunchi"]))
    if "banned_global_term" in flags and (global_banned & {"chuchi", "chuchiyan", "chunchi"}):
        res = re.sub(r"\b(meri)\s+(?:chuchi|chuchiyan|chunchi)\b", lambda m: ("Mere" if m.group(1)[0].isupper() else "mere") + " boobs", res, flags=re.I)
        res = re.sub(r"\b(tumhari)\s+(?:chuchi|chuchiyan|chunchi)\b", lambda m: ("Tumhare" if m.group(1)[0].isupper() else "tumhare") + " boobs", res, flags=re.I)
        res = re.sub(r"\b(uski)\s+(?:chuchi|chuchiyan|chunchi)\b", lambda m: ("Uske" if m.group(1)[0].isupper() else "uske") + " boobs", res, flags=re.I)
        res = re.sub(r"\b(iski)\s+(?:chuchi|chuchiyan|chunchi)\b", lambda m: ("Iske" if m.group(1)[0].isupper() else "iske") + " boobs", res, flags=re.I)
        res = re.sub(r"\b(apni)\s+(?:chuchi|chuchiyan|chunchi)\b", lambda m: ("Apne" if m.group(1)[0].isupper() else "apne") + " boobs", res, flags=re.I)
        res = re.sub(r"\b(?:chuchi|chuchiyan|chunchi)\b", "boobs", res, flags=re.I)

    male_only = set(_get_term_list("male_only_terms", ["chhaati"]))
    if "male_only_term_for_female" in flags and "chhaati" in male_only:
        mc_gender = speaker_role_for("mc").get("gender", "unknown")
        if mc_gender == "female":
            res = re.sub(r"(\[player_name\])\s+ki\s+chha+ti\b", r"\1 ke boobs", res, flags=re.I)
        res = re.sub(r"\b(meri)\s+chha+ti\b", lambda m: ("Mere" if m.group(1)[0].isupper() else "mere") + " boobs", res, flags=re.I)
        res = re.sub(r"\b(tumhari)\s+chha+ti\b", lambda m: ("Tumhare" if m.group(1)[0].isupper() else "tumhare") + " boobs", res, flags=re.I)
        res = re.sub(r"\b(uski)\s+chha+ti\b", lambda m: ("Uske" if m.group(1)[0].isupper() else "uske") + " boobs", res, flags=re.I)
        res = re.sub(r"\b(iski)\s+chha+ti\b", lambda m: ("Iske" if m.group(1)[0].isupper() else "iske") + " boobs", res, flags=re.I)
        res = re.sub(r"\b(apni)\s+chha+ti\b", lambda m: ("Apne" if m.group(1)[0].isupper() else "apne") + " boobs", res, flags=re.I)
        res = re.sub(r"\bchha+ti\b", "chest", res, flags=re.I)

    res = unmask_tags(res, br, bc)
    return res, (res != inner_text)


def scan_canon(
    inner_text: str,
    speaker: str | None,
    rel_path: str = "",
    addressee: str = "unknown",
    is_intimacy: bool = False,
    present_speakers: list[str] | None = None,
    mentioned_characters: list[str] | None = None,
) -> list[str]:
    """Scan dialogue against profile-overridable lexicon locks and optional relationship restrictions.
    When `preserve_source_relationships: true` (V3.0 default), all source family, romantic, and
    workplace relationships are permitted unless explicitly listed in `forbidden_relations` or
    `forbidden_kinship_terms_to_mc`.
    """
    reasons: list[str] = []
    if not inner_text:
        return reasons

    c_spk = canonical_character_id(speaker) if speaker else None
    c_addr = canonical_character_id(addressee)
    raw_lower = inner_text.lower()
    clean_text = strip_renpy_tags(inner_text)
    clean_lower = clean_text.lower()

    # 1. Profile-overridable lexicon locks (global banned, intimacy-only, male-only)
    reasons.extend(check_lexicon_locks(
        inner_text, c_spk, c_addr,
        rel_path=rel_path,
        is_intimacy=is_intimacy,
        present_speakers=present_speakers,
        mentioned_characters=mentioned_characters,
    ))

    # 2. Relationship restrictions (ONLY active when explicitly configured in game_config.json)
    cfg = _active_cfg()
    forbidden_kin_mc = [str(x).strip().lower() for x in (cfg.get("forbidden_kinship_terms_to_mc") or []) if str(x).strip()]
    forbidden_rels = [str(x).strip() for x in (cfg.get("forbidden_relations") or []) if str(x).strip()]
    forbidden_phrases = [str(x).strip().lower() for x in (cfg.get("forbidden_role_phrases") or []) if str(x).strip()]

    if forbidden_kin_mc:
        words = set(re.findall(r"[a-z']+", clean_lower))
        is_mc_involved = (
            c_spk in MC_SPEAKERS
            or c_addr in MC_SPEAKERS
            or bool(_MC_REF_RE.search(raw_lower))
            or (c_addr == "unknown" and speaker_role_for(c_spk).get("addresses_mc", False))
        )
        if is_mc_involved:
            hits = sorted(words & set(forbidden_kin_mc))
            if hits:
                reasons.append(f"forbidden_kinship_to_mc:{','.join(hits[:4])}")

    if forbidden_rels:
        for rule_pat in forbidden_rels:
            try:
                if re.search(rule_pat, clean_text, re.IGNORECASE):
                    reasons.append(f"canon_relation_conflict:{rule_pat[:32]}")
                    break
            except re.error:
                if rule_pat.lower() in clean_lower:
                    reasons.append(f"canon_relation_conflict:{rule_pat[:32]}")
                    break

    if forbidden_phrases:
        norm_space = re.sub(r"\s+", " ", clean_lower)
        for phrase in forbidden_phrases:
            if phrase in norm_space:
                reasons.append(f"role_conflict:{phrase[:32]}")
                break

    return reasons
