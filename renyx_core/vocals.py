"""Tier 2: Pre-AI vocal/SFX normalization, censored-asterisk masking,
and Rule SD-1 stage-direction verification.
Lives inside `zaynix_engine/` with zero hardcoded game/vendor paths.
[ZAYNIX Engine v3.0.0 — Multi-Game Localization Pipeline]
"""
import re

STAR_SPAN_RE = re.compile(r"\*[^*\n]+\*")
DISALLOWED_VOCAL_SOUNDS = {"pant", "gasp", "sigh", "yawn", "snore", "snoore", "angdai"}

_CENSORED_ASTERISK_RE = re.compile(
    r"\b(?:f\*+cking|f\*+ck\w*|sh\*+t\w*|b\*+tch\w*|a\*+hole\w*|c\*+ck\w*|p\*+ssy|d\*+ck\w*|m\*+therf\*+\w*)\b",
    re.IGNORECASE,
)


def mask_censored_asterisks(text: str) -> str:
    """Replace censored profanity asterisks (`f*cking`) with `_` before `*...*` stage-direction scanning."""
    if not text or "*" not in text:
        return text
    return _CENSORED_ASTERISK_RE.sub(lambda m: m.group(0).replace("*", "_"), text)


_WHISPER_RE = re.compile(
    r"^(?:(?:he|she|they|i|we|you)\s+)?whisper(?:s|ed|ing)?$",
    re.IGNORECASE,
)
_MANNER_ENGLISH_RE = re.compile(
    r"^(?:quietly|silently|slowly|softly|gently|calmly|nervously|shyly|anxiously|sadly|happily|"
    r"angrily|loudly|quickly|suddenly|hesitantly|nervous|awkwardly|relieved|sarcastically|playfully|"
    r"teasingly|seductively|breathlessly|weakly|faintly|lightly|sleepily|tiredly|bitterly|coldly|warmly)$",
    re.IGNORECASE,
)
_MANNER_HINGLISH_ALLOWED_RE = re.compile(
    r"^(?:dheere\s+se|chupke\s+se|chup\s+chaap|chupchap|halke\s+se|aaram\s+se|shanti\s+se|"
    r"sukoon\s+se|pyaar\s+se|narmi\s+se|ghabra\s+kar|ghabrate\s+hue|hichkichate\s+hue|"
    r"sharmate\s+hue|muskurate\s+hue|chhedte\s+hue|thande\s+lehje\s+mein|gusse\s+mein|halka\s+sa)$",
    re.IGNORECASE,
)
_BANNED_SD1_VERB_PHRASE_RE = re.compile(
    r"\b(?:bola|boli|bole|kaha|kahti|kehti|kehta|fusfus\w*|budbud\w*|whisper\s+kar\w*)\b",
    re.IGNORECASE,
)

# Public alias for triage.py
MANNER_CLASS_ENGLISH_INNER_RE = _MANNER_ENGLISH_RE

ALLOWED_STAR_CAPTION_RE = re.compile(
    r"^\*(?:"
    r"whisper(?:s|ed|ing)?"
    r"|dheere\s+se|chupke\s+se|chup\s+chaap|chupchap|halke\s+se|aaram\s+se|shanti\s+se"
    r"|sukoon\s+se|pyaar\s+se|narmi\s+se|ghabra\s+kar|ghabrate\s+hue|hichkichate\s+hue"
    r"|sharmate\s+hue|muskurate\s+hue|chhedte\s+hue|thande\s+lehje\s+mein|gusse\s+mein|halka\s+sa"
    r"|cough(?:s|ed|ing)?|ahem|sob(?:s|bed|bing)?|sniff(?:s|ed|ing)?|cry(?:ing)?|cries"
    r"|laugh(?:s|ed|ing)?|giggle(?:s|d|ing)?|chuckle(?:s|d|ing)?|snicker(?:s|ed|ing)?|smirk(?:s|ed|ing)?"
    r"|groan(?:s|ed|ing)?|moan(?:s|ed|ing)?|whimper(?:s|ed|ing)?|shudder(?:s|ed|ing)?"
    r"|gulp(?:s|ed|ing)?|swallow(?:s|ed|ing)?|hiccup(?:s|ped|ping)?|burp(?:s|ed|ing)?"
    r"|door\s+(?:opens?|closes?|slams?|creaks?|knocks?)|knock(?:s|ed|ing)?"
    r"|phone\s+(?:rings?|ringing|vibrates?|buzzes?)|ring(?:\s+ring)*|buzz(?:es|ing)?"
    r"|footsteps?|thunder|splash|click|beep|bell\s+rings?"
    r")!?\.{0,3}\*$",
    re.IGNORECASE,
)


def check_sd1_stage_direction(inner_text: str, orig_en: str = "") -> list[str]:
    """Rule SD-1 deterministic validator:
    - Whisper-class (*whisper* / *whispering* / *whispers* / *whispered*) MUST stay verbatim in English.
    - Manner-class (*quietly* / *slowly* / *softly* / etc.) MUST translate into Hinglish inside *...*.
    - Never leak stage direction words into spoken dialogue outside *...*.
    """
    if not orig_en or "*" not in orig_en:
        return []
    flags: list[str] = []
    en_spans = [
        m.group(0)[1:-1].strip()
        for m in STAR_SPAN_RE.finditer(mask_censored_asterisks(orig_en))
    ]
    hi_spans = [
        m.group(0)[1:-1].strip()
        for m in STAR_SPAN_RE.finditer(mask_censored_asterisks(inner_text or ""))
    ]
    if not en_spans:
        return []
    if len(hi_spans) != len(en_spans):
        flags.append(f"sd1_span_count_mismatch:{len(en_spans)}_to_{len(hi_spans)}")
        return flags

    spoken_outside = STAR_SPAN_RE.sub(" ", mask_censored_asterisks(inner_text or "")).lower()
    if re.search(r"\bwhisper(?:s|ed|ing)?\b", spoken_outside):
        flags.append("sd1_whisper_leaked_into_spoken")

    for en_in, hi_in in zip(en_spans, hi_spans):
        if _WHISPER_RE.fullmatch(en_in):
            if hi_in != en_in:
                flags.append(f"sd1_whisper_not_verbatim:{en_in}->{hi_in}")
        elif _MANNER_ENGLISH_RE.fullmatch(en_in):
            if _MANNER_ENGLISH_RE.fullmatch(hi_in) or _WHISPER_RE.fullmatch(hi_in):
                flags.append(f"sd1_untranslated_manner:{hi_in}")
            elif (
                _BANNED_SD1_VERB_PHRASE_RE.search(hi_in)
                or not _MANNER_HINGLISH_ALLOWED_RE.fullmatch(hi_in)
            ):
                flags.append(f"sd1_bad_manner_phrase:{hi_in[:24]}")
    return flags


def collapse_stretched_letters(word: str) -> str:
    """Collapse repeated letters (`ooohhh` -> `oh`, `yeeessss` -> `yes`) for vocal detection."""
    return re.sub(r"([a-zA-Z])\1+", r"\1", (word or "").lower())


def is_pure_interjection_token(word: str) -> bool:
    """True when `word` is a pure vocal/laughter/moan/interjection even if letters are stretched."""
    w = (word or "").lower().strip("'")
    if not w or not w.isalpha():
        return False
    if PURE_INTERJECTION_RE.fullmatch(w):
        return True
    collapsed = collapse_stretched_letters(w)
    if len(collapsed) >= 2 and PURE_INTERJECTION_RE.fullmatch(collapsed):
        return True
    if re.fullmatch(r"(?:ha|he|hi|ho|hm|ah|oh|uh|mm|mn|hn|ng|sh|zz)+[hgm]?", w):
        return True
    return False


# Standalone vocal / groan / laughter / cough / sneeze / sigh lines
STRICT_STANDALONE_VOCAL_RE = re.compile(
    r"^(?:"
    r"a+h+|o+h+|u+h+|m+h+|h+m+|m+|u+m+|e+h+|o+w+|a+w+|a+r+g+h+|u+g+h+|p+h+e+w+|"
    r"h+u+h+|h+a+h+|h+a+a+h+|h+u+f+|h+f+|k+h+k+h+|p+f+f+|t+s+k+|s+h+|p+s+s+t+|z{2,}|"
    r"m+w+a+h+|m+p+f+|s+h+l+u+r+p+|h+n+g+|"
    r"(?:ha){2,}h?|he(?:he)+h?|hi(?:hi)+|ho(?:ho)+|mwahaha+|"
    r"ahem|achoo|cough(?:\s+cough)*|sob(?:\s+sob)*|sniff(?:\s+sniff)*|gulp|"
    r"sigh(?:\.{2,3})?|gasp(?:\.{2,3}|!)?|yawn(?:\.{2,3})?|pant(?:\s+pant)*|moan(?:\.{2,3})?|groan(?:\.{2,3})?"
    r")(?:[\s,!?.…~-]+(?:"
    r"a+h+|o+h+|u+h+|m+h+|h+m+|m+|u+m+|e+h+|o+w+|a+w+|a+r+g+h+|u+g+h+|p+h+e+w+|"
    r"h+u+h+|h+a+h+|h+a+a+h+|h+u+f+|h+f+|k+h+k+h+|p+f+f+|t+s+k+|s+h+|p+s+s+t+|z{2,}|"
    r"m+w+a+h+|m+p+f+|s+h+l+u+r+p+|h+n+g+|"
    r"(?:ha){2,}h?|he(?:he)+h?|hi(?:hi)+|ho(?:ho)+|mwahaha+|"
    r"ahem|achoo|cough(?:\s+cough)*|sob(?:\s+sob)*|sniff(?:\s+sniff)*|gulp|"
    r"sigh(?:\.{2,3})?|gasp(?:\.{2,3}|!)?|yawn(?:\.{2,3})?|pant(?:\s+pant)*|moan(?:\.{2,3})?|groan(?:\.{2,3})?"
    r"))*[\s,!?.…~-]*$",
    re.IGNORECASE,
)

PURE_INTERJECTION_RE = STRICT_STANDALONE_VOCAL_RE


def _preserve_case_token(src: str, repl: str) -> str:
    if src.isupper():
        return repl.upper()
    if src and src[0].isupper():
        return repl[0].upper() + repl[1:]
    return repl


_BARE_VOCAL_CAP_SUBS = [
    (re.compile(r"\*\s*yawn(?:ing|s)?[!?.…]*\s*\*", re.I), "Haah..."),
    (re.compile(r"\*\s*sigh(?:ing|s)?[!?.…]*\s*\*", re.I), "Haah..."),
    (re.compile(r"\*\s*gasp(?:ing|s)?[!?.…]*\s*\*", re.I), "Aah!"),
    (re.compile(r"\*\s*pant(?:\s+pant|ing|s)?[!?.…]*\s*\*", re.I), "Huff... huff..."),
    (re.compile(r"\*\s*snor(?:e|ing|es)[!?.…]*\s*\*", re.I), "Zzz..."),
    (re.compile(r"\*\s*angdai[!?.…]*\s*\*", re.I), "Haah..."),
    (
        re.compile(r"\bsigh(\.{2,3}|!)?\b", re.I),
        lambda m: _preserve_case_token(m.group(0), "haah") + (m.group(1) or "..."),
    ),
    (
        re.compile(r"\bgasp(\.{2,3}|!)?\b", re.I),
        lambda m: _preserve_case_token(m.group(0), "aah") + (m.group(1) or "!"),
    ),
    (
        re.compile(r"\byawn(\.{2,3}|!)?\b", re.I),
        lambda m: _preserve_case_token(m.group(0), "haah") + (m.group(1) or "..."),
    ),
    (
        re.compile(r"\bpant\s+pant\b", re.I),
        lambda m: _preserve_case_token(m.group(0)[:4], "huff") + "... huff...",
    ),
    (
        re.compile(r"\bmoan(\.{2,3}|!)?\b", re.I),
        lambda m: _preserve_case_token(m.group(0), "aah") + (m.group(1) or "..."),
    ),
    (
        re.compile(r"\bgroan(\.{2,3}|!)?\b", re.I),
        lambda m: _preserve_case_token(m.group(0), "uhh") + (m.group(1) or "..."),
    ),
]


def unwrap_plain_vocal_stars(text: str) -> str:
    """Unwrap *Aah!* / *Hmm...* / *Zzz...* into clean Aah! / Hmm... / Zzz... while keeping valid stage directions."""
    if not text or "*" not in text:
        return text

    def _repl(m: re.Match) -> str:
        full = m.group(0)
        inner = full[1:-1].strip()
        if ALLOWED_STAR_CAPTION_RE.fullmatch(full):
            return full
        if STRICT_STANDALONE_VOCAL_RE.fullmatch(inner):
            return inner
        return full

    return STAR_SPAN_RE.sub(_repl, text)


def preprocess_vocals(text: str) -> tuple[str, bool]:
    """Pre-AI vocal conditioning:
    Returns (conditioned_text, is_standalone_vocal_resolved).
    """
    if not text:
        return "", False
    t = text.strip()
    for pat, repl in _BARE_VOCAL_CAP_SUBS:
        t = pat.sub(repl, t)
    t = unwrap_plain_vocal_stars(t)
    t = re.sub(r"\s{2,}", " ", t).strip()

    no_tags = re.sub(r"\[[^\[\]]+\]|\{[^{}]+\}", " ", t).strip()
    if no_tags and STRICT_STANDALONE_VOCAL_RE.fullmatch(no_tags):
        return t, True
    return t, False
