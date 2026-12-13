"""Tier 2: Phase 1 initial translation triage (strips *...* cues before checking).
Reads game-specific UI/universal exempt lines and force-translate terms from active profile.
[ZAYNIX Engine v3.0.0 — Multi-Game Localization Pipeline]
"""
import re
from . import config
from .canon import get_speaker_alias_map, get_vocative_name_map
from .guards_structural import is_asset_or_path, strip_renpy_tags
from .guards_style import (
    AMBIGUOUS_ENG_HI_WORDS,
    ENGLISH_STRUCTURAL_STOPWORDS,
    HINGLISH_MARKERS,
    LOANWORD_WHITELIST,
    _UNIVERSAL_GREETING_WORDS,
    count_english_content_words,
    is_ui_or_universal_exempt,
)
from .vocals import (
    MANNER_CLASS_ENGLISH_INNER_RE,
    STAR_SPAN_RE,
    STRICT_STANDALONE_VOCAL_RE,
    is_pure_interjection_token,
    mask_censored_asterisks,
)

_BASE_FORCE_TRANSLATE_TERMS = {
    "mom", "mum", "mummy", "mommy", "mother", "dad", "daddy", "father", "papa",
    "aunt", "auntie", "aunty", "uncle", "sis", "sister", "bro", "brother",
    "son", "nephew", "niece", "cousin", "employee",
}

# Short English question/response/slang words that MUST trigger translation when hinglish_count == 0
_SHORT_ENGLISH_TRIGGERS = {
    "why", "who", "how", "what", "where", "when", "which", "whose",
    "yes", "no", "nope", "yep", "yeah", "way", "see", "ya", "try", "nice", "good",
    "sure", "thing", "really", "course", "never", "mind", "shut", "up", "down",
    "come", "stop", "help", "wait", "go", "let's", "lets", "ready", "done",
    "fine", "job", "right", "wrong", "true", "false", "please", "sorry", "thanks",
    "here", "there", "now", "later", "soon", "maybe", "always", "nothing", "something",
    "everything", "everyone", "nobody", "someone", "anyone", "okay", "fuck", "fucking", "shit",
}


def _get_force_translate_terms() -> set[str]:
    terms = set(_BASE_FORCE_TRANSLATE_TERMS)
    prof = getattr(config, "ACTIVE_PROFILE", None)
    cfg = prof.config if prof is not None else {}
    for item in (cfg.get("force_translate_terms") or []):
        tok = str(item).strip().lower()
        if tok:
            terms.add(tok)
    for alias_key in get_speaker_alias_map():
        if alias_key and " " not in alias_key and alias_key != "player":
            terms.add(alias_key)
    return terms


def needs_initial_translation(text: str) -> bool:
    if not text or is_asset_or_path(text):
        return False
    has_bracket_tag = "[" in text and "]" in text
    clean = mask_censored_asterisks(strip_renpy_tags(text).strip())

    # Any untranslated English manner stage direction (*quietly*, *slowly*, etc.) MUST route to AI
    for sm in STAR_SPAN_RE.finditer(clean):
        inner = sm.group(0)[1:-1].strip()
        if MANNER_CLASS_ENGLISH_INNER_RE.fullmatch(inner):
            return True

    spoken_only = STAR_SPAN_RE.sub(" ", clean).strip()
    if not spoken_only or STRICT_STANDALONE_VOCAL_RE.fullmatch(spoken_only) or is_ui_or_universal_exempt(spoken_only):
        return False
    words = re.findall(r"[a-zA-Z']+", spoken_only.lower())
    if not words:
        return False

    hinglish_count = sum(1 for w in words if w in HINGLISH_MARKERS and w not in AMBIGUOUS_ENG_HI_WORDS)
    force_terms = _get_force_translate_terms()
    voc_map = get_vocative_name_map()

    # Never bypass translation when short greeting contains kinship/alias/profile-forced terms
    if any(w in force_terms for w in words):
        if hinglish_count == 0:
            return True

    # Pure name + non-verbal interjection callouts (e.g. "Hey, Bob!", "Good afternoon, Sarah!")
    name_words = [w for w in words if w in voc_map and w not in force_terms]
    non_name_words = [w for w in words if w not in voc_map and not STRICT_STANDALONE_VOCAL_RE.fullmatch(w)]
    if not non_name_words and not any(w in force_terms for w in words):
        return False
    if (
        not has_bracket_tag
        and name_words
        and not any(w in force_terms for w in words)
        and all(w in _UNIVERSAL_GREETING_WORDS for w in non_name_words)
    ):
        return False

    eng_struct = sum(1 for w in words if w in ENGLISH_STRUCTURAL_STOPWORDS)
    eng_content = count_english_content_words(spoken_only)
    eng_short = sum(1 for w in words if w in _SHORT_ENGLISH_TRIGGERS)
    eng_any = sum(1 for w in non_name_words if w in ENGLISH_STRUCTURAL_STOPWORDS or w in LOANWORD_WHITELIST) + eng_content + eng_short

    if hinglish_count == 0:
        if len(words) <= 3 and eng_any == 0 and not has_bracket_tag:
            # Force translation if any word is neither a known Hinglish marker nor a pure interjection token
            if any(
                w not in HINGLISH_MARKERS and not is_pure_interjection_token(w)
                for w in words
            ):
                return True
            return False
        return True
    if len(words) >= 3 and (eng_struct >= 3 or eng_content >= 3) and (hinglish_count / max(1, len(words))) < 0.25:
        return True
    return False
