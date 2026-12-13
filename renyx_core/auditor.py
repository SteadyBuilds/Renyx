"""Tier 3 Aggregator: Runs Priority 1 (Structural) -> Priority 2 (Canon) ->
Priority 3 (Grammar) -> Priority 4 (Style / SD-1) in strict sequence + tag-safe deterministic healers.
[ZAYNIX Engine v3.0.0 — Multi-Game Localization Pipeline]
"""
import re
from .canon import resolve_canonical_placeholders
from .guards_canon import autofix_lexicon_locks, scan_canon
from .guards_grammar import (
    autofix_addressee_gender,
    autofix_broken_verb,
    autofix_intransitive_hil,
    autofix_mc_tu_register,
    autofix_missing_ergative_ne,
    autofix_self_gender,
    autofix_tu_to_mc,
    scan_grammar,
)
from .guards_structural import is_asset_or_path, mask_tags, scan_structural, unmask_tags
from .guards_style import (
    autofix_deixis_wahan_se,
    autofix_sense_nahi_banata,
    autofix_spelled_time_numbers,
    autofix_tareeqa,
    scan_style,
)
from .vocals import preprocess_vocals

RELATIONSHIP_FLAG_PREFIXES = {
    "forbidden_kinship_to_mc",
    "orphaned_religious_strip",
    "role_conflict",
    "canon_relation_conflict",
    "tu_to_mc",
    "mc_register_to_",
    "ambiguous_group_address",
    "aunty_to_elder",
    "maam_for_restricted_character",
    "honorific_3p_",
    "banned_bhai",
    "wrong_addressee_gender_agreement",
    "female_speaker_masc_verb",
    "male_speaker_fem_verb",
    "broken_verb_construction",
    "intransitive_hil_for_hila",
    "deixis_wahan_se_nikal",
    "banned_dhakel_verb",
    "authority_register",
    "mixed_ruko_tu",
    "missing_tag",
    "added_tag",
    "unbalanced_tag",
    "missing_format_spec",
    "added_format_spec",
    "non_latin_script",
    "null_or_sentinel_output",
    "ergative_intransitive_clash",
    "missing_ergative_ne",
    "female_male_slang",
    "male_fem_exclamation",
    "banned_global_term",
    "male_only_term_for_female",
    "intimacy_only_term_outside_intimacy",
    "ek_stuffing_calque",
    "sd1_",
}

# Mapping masculine possessive -> feminine for `iska/uska/mera/tumhara + poori/puri` healer
_MASC_POSS_TO_FEM: dict[str, str] = {
    "iska": "iski",
    "uska": "uski",
    "mera": "meri",
    "tumhara": "tumhari",
}


def scan_all_priorities(
    inner_text: str,
    raw_line: str,
    speaker: str | None,
    rel_path: str = "",
    addressee: str = "unknown",
    orig_en: str = "",
    scene_speakers: list[str] | None = None,
    multi_addressees: list[str] | None = None,
    is_intimacy: bool = False,
    present_speakers: list[str] | None = None,
    mentioned_characters: list[str] | None = None,
) -> list[str]:
    if is_asset_or_path(inner_text):
        return []
    reasons: list[str] = []
    reasons.extend(scan_structural(inner_text, raw_line, orig_en))
    reasons.extend(scan_canon(
        inner_text, speaker, rel_path, addressee,
        is_intimacy=is_intimacy,
        present_speakers=present_speakers or scene_speakers,
        mentioned_characters=mentioned_characters,
    ))
    reasons.extend(scan_grammar(
        inner_text, speaker, rel_path, addressee,
        present_speakers or scene_speakers,
        multi_addressees=multi_addressees,
    ))

    style_reasons = scan_style(
        inner_text, orig_en,
        speaker=speaker,
        rel_path=rel_path,
        addressee=addressee,
        scene_speakers=present_speakers or scene_speakers,
    )

    # Exempt pure vocal/SFX lines from untranslated_english flag
    _, is_vocal = preprocess_vocals(inner_text)
    if is_vocal:
        style_reasons = [r for r in style_reasons if r != "untranslated_english"]

    reasons.extend(style_reasons)

    seen, out = set(), []
    for r in reasons:
        if r not in seen:
            seen.add(r)
            out.append(r)
    return out


def _case_match(src: str, repl: str) -> str:
    if src.isupper():
        return repl.upper()
    if src and src[0].isupper():
        return repl[0].upper() + repl[1:]
    return repl


def apply_deterministic_healers(
    text: str,
    speaker: str | None,
    addressee: str = "unknown",
    scene_speakers: list[str] | None = None,
    present_speakers: list[str] | None = None,
    mentioned_characters: list[str] | None = None,
) -> tuple[str, dict]:
    """Run all safe zero-API deterministic healers with strict Ren'Py tag masking & case preservation."""
    stats = {
        "tu": 0,
        "mc_tu": 0,
        "gender": 0,
        "broken_verb": 0,
        "placeholders": 0,
        "hil_hila": 0,
        "deixis": 0,
        "lexicon_locks": 0,
        "tareeqa": 0,
        "spelled_time": 0,
        "sense_nahi_banata": 0,
        "ergative": 0,
    }
    t_ph, ph_cnt = resolve_canonical_placeholders(text, speaker=speaker)
    if ph_cnt:
        stats["placeholders"] += ph_cnt

    # Protect escaped quotes from regex healers
    t_ph = t_ph.replace('\\"', "~ESQ~")
    t, br, bc = mask_tags(t_ph)
    t = re.sub(r"\bHaah\.{0,3}\s*\?!", "Huh?!", t)
    t = re.sub(r"\bhaah\.{0,3}\s*\?!", "huh?!", t)
    t = re.sub(r"\b(mere)\s+(gaand|gand|chut|pussy)\b", lambda m: f"{_case_match(m.group(1), 'meri')} {m.group(2)}", t, flags=re.I)
    t = re.sub(r"\b(meri)\s+(lund|cock|dick)\b", lambda m: f"{_case_match(m.group(1), 'mera')} {m.group(2)}", t, flags=re.I)
    t = re.sub(r"\b(ghatiye)\b", lambda m: _case_match(m.group(1), "ghatiya"), t, flags=re.I)
    t = re.sub(r"\bY-Yes\b", "H-Haan", t)
    t = re.sub(r"\bD-Kya\b", "K-Kya", t)
    t = re.sub(r"\bKya-Kya\b", "K-Kya", t)
    t = re.sub(r"\bkya-kya\b", "k-kya", t)
    t = re.sub(r"\b(paanv|panv)\b", lambda m: _case_match(m.group(1), "pair"), t, flags=re.I)
    t = re.sub(r"\b(shuka?r)\s+hai\b", lambda m: _case_match(m.group(1), "achha") + " hua", t, flags=re.I)
    t = re.sub(r"\bunne\b", lambda m: _case_match(m.group(0), "unhone"), t, flags=re.I)
    t = re.sub(r"\*(dhoor)(\s+se)\*", lambda m: f"*{_case_match(m.group(1), 'door')}{m.group(2)}*", t, flags=re.I)
    t = re.sub(r"\bpauungi\b", lambda m: _case_match(m.group(0), "paungi"), t, flags=re.I)
    t = re.sub(r"\bgaare\b(?=\s*,?\s*(?:garam|hot|semen|cum|maal))", lambda m: _case_match(m.group(0), "gaadhe"), t, flags=re.I)
    t = re.sub(r"\b(chhote\s+se|bekaar)\s+(kede)\b", lambda m: f"{m.group(1)} {_case_match(m.group(2), 'keede')}", t, flags=re.I)
    t = re.sub(r"\bzyadah\b", lambda m: _case_match(m.group(0), "zyada"), t, flags=re.I)
    t = re.sub(r"\b(isakia|isaki)\b", lambda m: _case_match(m.group(0), "iski"), t, flags=re.I)
    t = re.sub(r"\bcame\s+hua\s+hu\b", lambda m: _case_match(m.group(0)[:4], "cum") + " kiya hai", t, flags=re.I)
    t = re.sub(
        r"\b(iska|uska|mera|tumhara)\s+(poori|puri)\b",
        lambda m: f"{_case_match(m.group(1), _MASC_POSS_TO_FEM[m.group(1).lower()])} {m.group(2)}",
        t,
        flags=re.I,
    )
    t = re.sub(r"\b(ye|yeh|woh|wo|ki|ko|se|mein|ne)\s+\1\b", r"\1", t, flags=re.I)
    t = re.sub(r"\bfaydemands\b", "faydemand", t, flags=re.I)
    t = re.sub(r"\bpussy\s+ko\b", lambda m: "Pussy mein" if m.group(0)[0].isupper() else "pussy mein", t, flags=re.I)
    t = re.sub(r"\bcha(?:hu|hau)\b", lambda m: _case_match(m.group(0), "chaahu"), t, flags=re.I)
    t = unmask_tags(t, br, bc)

    t, c_bv = autofix_broken_verb(t)
    if c_bv:
        stats["broken_verb"] += 1
    t, c_hil = autofix_intransitive_hil(t)
    if c_hil:
        stats["hil_hila"] += 1
    t, c_dx = autofix_deixis_wahan_se(t)
    if c_dx:
        stats["deixis"] += 1
    t, c_lex = autofix_lexicon_locks(
        t, speaker, addressee,
        present_speakers=present_speakers or scene_speakers,
        mentioned_characters=mentioned_characters,
    )
    if c_lex:
        stats["lexicon_locks"] += 1
    t, c_tq = autofix_tareeqa(t)
    if c_tq:
        stats["tareeqa"] += 1
    t, c_tn = autofix_spelled_time_numbers(t)
    if c_tn:
        stats["spelled_time"] += 1
    t, c_snb = autofix_sense_nahi_banata(t)
    if c_snb:
        stats["sense_nahi_banata"] += 1
    t, c_tu = autofix_tu_to_mc(t, speaker, addressee)
    if c_tu:
        stats["tu"] += 1
    t, c_mctu = autofix_mc_tu_register(t, speaker, addressee)
    if c_mctu:
        stats["mc_tu"] += 1
        stats["tu"] += 1
    t, c_sg = autofix_self_gender(t, speaker)
    if c_sg:
        stats["gender"] += 1
    t, c_g = autofix_addressee_gender(t, speaker, addressee)
    if c_g:
        stats["gender"] += 1
    t, c_erg = autofix_missing_ergative_ne(t, speaker)
    if c_erg:
        stats["ergative"] += 1

    # Restore escaped quotes
    t = t.replace("~ESQ~", '\\"')
    return t, stats
