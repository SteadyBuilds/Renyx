"""Tier 0: RENYX Engine V3.0 Hybrid Game Profile Loader.
Loads `profiles/<game_id>/story_bible.md` (plain-English world/character/register rules)
and optional `profiles/<game_id>/game_config.json` (lightweight deterministic overrides),
merging safe generic defaults and computing granular prompt-only vs. filter-only hashes.
"""
from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Any

DEFAULT_PROFILES_DIR = Path(__file__).resolve().parent.parent / "profiles"

# Keys in game_config.json that directly alter LLM prompts or canonical prompt compilation.
# Changes to any other keys (e.g., repo_paths, ui_and_universal_exempt_lines, extra_urban_allowlist)
# update filter_hash ONLY and NEVER invalidate existing .rpy prompt-hashed caches.
PROMPT_AFFECTING_CONFIG_KEYS = (
    "game_id",
    "game_title",
    "mc_gender",
    "preserve_source_relationships",
    "characters",
    "character_aliases",
    "canonical_placeholders",
    "player_alias_placeholders",
    "forbidden_relations",
    "forbidden_kinship_terms_to_mc",
    "stage1_preswap_rules",
    "intimacy_only_terms",
    "male_only_terms",
    "prompt_overrides",
)

DEFAULT_GAME_CONFIG: dict[str, Any] = {
    "game_id": "default",
    "game_title": "Generic Ren'Py AVN",
    "mc_gender": "unknown",  # "male" | "female" | "unknown" (synced automatically with characters["mc"]["gender"])
    "source_port_vendor": None,  # Set to "bozzu" ONLY when porting a Bozzu Android script
    "preserve_source_relationships": True,
    "branch_policy": "smart_diff",  # "smart_diff" | "independent"
    "code_unifier_enabled": False,
    "repo_paths": {
        "target_sub": "scripts/en",
        "target_fallback": "scripts",
        "output_prefix": "renyx_out",
    },
    # Optional deterministic character registry:
    # { "<canon_id>": { "role": str, "gender": "male"|"female"|"unknown", "register": str, "addresses_mc": bool, "mc_register_to": str } }
    # Any speaker absent from this map safely defaults to gender="unknown" (audit-warn only, zero R1-R3 repair burn).
    "characters": {},
    "character_aliases": {
        "player": "mc",
    },
    "canonical_placeholders": {},
    "player_alias_placeholders": [],
    # Relationship restrictions (empty by default when preserve_source_relationships=True)
    "forbidden_relations": [],
    "forbidden_kinship_terms_to_mc": [],
    # Lexicon & style overrides (override or extend baseline lists)
    "intimacy_only_terms": ["mommy"],
    "male_only_terms": ["chhaati"],
    "global_banned_terms": ["chuchi", "chuchiyan", "chunchi"],
    "female_banned_male_slang": [
        "saala", "saale", "saali", "sala", "behenchod", "bhenchod",
        "madarchod", "chutiya", "bkl", "bsdk", "bhosdike", "laude",
    ],
    "male_banned_exclamations": ["haaye"],
    "extra_literary_or_stiff_words": [],
    "remove_literary_or_stiff_words": [],
    "extra_urban_allowlist": [],
    "remove_urban_allowlist": [],
    # Triage & UI exemptions
    "ui_and_universal_exempt_lines": [],
    "force_translate_terms": [],
    # Safety Stage-1 optional pre-swap rules: list of {"pattern": regex_str, "replacement": str, "scope": "always"}
    "stage1_preswap_rules": [],
    # Optional prompt appendix/rules
    "prompt_overrides": {
        "extra_translate_rules": "",
        "extra_critic_rules": "",
        "extra_repair_rules": "",
    },
}

DEFAULT_STORY_BIBLE_MD = """# Story Bible — Default Multi-Game Profile

## Protagonist & World Rules
- **MC (`[player_name]`)**: Main protagonist (gender determined by active profile or script context). Preserve all source family, romantic, workplace, and social relationships exactly as written in the English script unless explicitly overridden below.
- **Voice & Tone**: Natural, spoken 22-year-old urban Romanized Hinglish (100% Latin A-Z, zero Devanagari/Arabic, straight ASCII quotes, single-line strings).
- **Respect Hierarchy**:
  - Use `tum` by default between peers, friends, partners, and younger/same-age characters.
  - Use `aap` when speaking to parents, elders, teachers, principals, bosses, or authority figures.
  - Never allow `tu` / `tera` / `tujhe` toward MC unless explicitly permitted by character rules.
- **Stage Directions (Rule SD-1)**:
  - Preserve `*whisper*` / `*whispering*` / `*whispers*` / `*whispered*` verbatim in English.
  - Translate manner cues (`*quietly*`, `*slowly*`, `*softly*`, `*gently*`, `*calmly*`) into natural Hinglish inside `*...*`.
"""


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = copy.deepcopy(base)
    for k, v in (override or {}).items():
        if isinstance(v, dict) and isinstance(merged.get(k), dict):
            merged[k] = _deep_merge(merged[k], v)
        else:
            merged[k] = copy.deepcopy(v)
    return merged


def _normalize_gender(val: Any) -> str:
    g = str(val or "unknown").strip().lower()
    return g if g in ("male", "female", "unknown") else "unknown"


def _normalize_character_entry(cid: str, raw_entry: dict[str, Any] | None) -> dict[str, Any]:
    entry = dict(raw_entry or {})
    gender = _normalize_gender(entry.get("gender"))
    return {
        "role": str(entry.get("role") or f"{cid}/character").strip(),
        "gender": gender,
        "register": str(entry.get("register") or "peer").strip().lower(),
        "addresses_mc": bool(entry.get("addresses_mc", cid != "mc")),
        "mc_register_to": str(entry.get("mc_register_to") or ("self" if cid == "mc" else "tum")).strip().lower(),
        "calls_mc": str(entry.get("calls_mc") or "[player_name]").strip(),
        "notes": str(entry.get("notes") or "").strip(),
    }


def compute_prompt_hash(story_bible_md: str, game_config: dict[str, Any], extra_salt: str = "") -> str:
    """Granular 8-char hash computed STRICTLY from prompt-affecting content:
    story_bible.md + prompt-relevant register/relationship fields in game_config.json.
    Post-AI filter tweaks (UI exemptions, allowlists, repo_paths) NEVER invalidate .rpy prompt caches.
    """
    prompt_subset = {
        k: game_config.get(k)
        for k in PROMPT_AFFECTING_CONFIG_KEYS
        if k in game_config
    }
    blob = (
        f"RENYX_V3_PROMPT_HASH|{extra_salt}\n"
        + (story_bible_md or "").strip()
        + "\n---\n"
        + json.dumps(prompt_subset, sort_keys=True, ensure_ascii=False)
    )
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:8]


def compute_filter_hash(game_config: dict[str, Any]) -> str:
    """8-char hash of non-prompt post-AI filter & path settings (for audit/telemetry tracking only)."""
    filter_subset = {
        k: v for k, v in game_config.items()
        if k not in PROMPT_AFFECTING_CONFIG_KEYS
    }
    blob = json.dumps(filter_subset, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()[:8]


class GameProfile:
    """Resolved hybrid profile combining plain-English story_bible.md + merged game_config.json."""

    def __init__(
        self,
        game_id: str,
        story_bible_md: str,
        config_data: dict[str, Any],
        profile_dir: Path | None = None,
    ) -> None:
        self.game_id = game_id
        self.profile_dir = profile_dir
        self.story_bible_md = (story_bible_md or "").strip() or DEFAULT_STORY_BIBLE_MD.strip()
        self.config = _deep_merge(DEFAULT_GAME_CONFIG, config_data or {})
        self.config["game_id"] = game_id

        # Normalize character entries with safe gender="unknown" fallback
        raw_chars = self.config.get("characters") or {}
        norm_chars: dict[str, dict[str, Any]] = {}
        for raw_cid, raw_meta in raw_chars.items():
            cid = str(raw_cid).strip().lower()
            if cid:
                norm_chars[cid] = _normalize_character_entry(cid, raw_meta)

        # Synchronize top-level mc_gender and characters["mc"]["gender"] cleanly
        top_mc_gender = _normalize_gender(self.config.get("mc_gender"))
        if "mc" in norm_chars:
            char_mc_gender = _normalize_gender(norm_chars["mc"].get("gender"))
            resolved_mc_gender = char_mc_gender if char_mc_gender != "unknown" else top_mc_gender
            norm_chars["mc"]["gender"] = resolved_mc_gender
        else:
            resolved_mc_gender = top_mc_gender
            norm_chars["mc"] = _normalize_character_entry(
                "mc",
                {
                    "role": "protagonist",
                    "gender": resolved_mc_gender,
                    "register": "peer",
                    "addresses_mc": False,
                    "mc_register_to": "self",
                    "calls_mc": "[player_name]",
                    "notes": "",
                },
            )
        self.config["mc_gender"] = resolved_mc_gender
        self.config["characters"] = norm_chars

        # Normalize aliases to lowercase
        raw_aliases = self.config.get("character_aliases") or {}
        self.config["character_aliases"] = {
            str(k).strip().lower(): str(v).strip().lower()
            for k, v in raw_aliases.items()
            if str(k).strip() and str(v).strip()
        }

        self.prompt_hash = compute_prompt_hash(self.story_bible_md, self.config)
        self.filter_hash = compute_filter_hash(self.config)

    @property
    def game_title(self) -> str:
        return str(self.config.get("game_title") or self.game_id)

    @property
    def mc_gender(self) -> str:
        return _normalize_gender(self.config.get("mc_gender"))

    @property
    def source_port_vendor(self) -> str | None:
        val = self.config.get("source_port_vendor")
        return str(val).strip().lower() if val else None

    @property
    def preserve_source_relationships(self) -> bool:
        return bool(self.config.get("preserve_source_relationships", True))

    @property
    def branch_policy(self) -> str:
        return str(self.config.get("branch_policy") or "smart_diff").strip().lower()

    @property
    def code_unifier_enabled(self) -> bool:
        return bool(self.config.get("code_unifier_enabled", False))

    def get_character(self, speaker_id: str | None) -> dict[str, Any]:
        """Lookup canonical character metadata; unprofiled/minor speakers default to gender='unknown'."""
        if not speaker_id:
            return {
                "role": "narrator",
                "gender": "unknown",
                "register": "narrator",
                "addresses_mc": False,
                "mc_register_to": "none",
                "calls_mc": "[player_name]",
                "notes": "",
            }
        cid = str(speaker_id).strip().lower()
        cid = self.config["character_aliases"].get(cid, cid)
        if cid in self.config["characters"]:
            return self.config["characters"][cid]
        return {
            "role": "unknown",
            "gender": "unknown",
            "register": "peer",
            "addresses_mc": True,
            "mc_register_to": "tum",
            "calls_mc": "[player_name]",
            "notes": "",
        }

    def build_compiled_bible_block(self) -> str:
        """Compile plain-English story_bible.md + structured character/relationship summary for LLM prompts."""
        lines = [
            f"ACTIVE GAME PROFILE: {self.game_title} (id={self.game_id}, mc_gender={self.mc_gender}, preserve_source_relationships={self.preserve_source_relationships})",
            "",
            self.story_bible_md,
        ]
        chars = self.config.get("characters") or {}
        if chars:
            lines.append("\nSTRUCTURED CHARACTER REGISTRY (DETERMINISTIC HINTS):")
            for cid, meta in chars.items():
                note_part = f" | note: {meta['notes']}" if meta.get("notes") else ""
                lines.append(
                    f"- {cid}: role={meta['role']}, gender={meta['gender']}, "
                    f"mc_uses={meta['mc_register_to']}, calls_mc={meta['calls_mc']}{note_part}"
                )
        forbidden_rels = self.config.get("forbidden_relations") or []
        forbidden_kin = self.config.get("forbidden_kinship_terms_to_mc") or []
        if not self.preserve_source_relationships or forbidden_rels or forbidden_kin:
            lines.append("\nEXPLICIT PROFILE RELATIONSHIP OVERRIDES:")
            if forbidden_rels:
                lines.append(f"- Forbidden relationship pairings/claims: {', '.join(forbidden_rels)}")
            if forbidden_kin:
                lines.append(f"- Forbidden kinship terms toward MC: {', '.join(forbidden_kin)}")
        else:
            lines.append(
                "\nSOURCE RELATIONSHIP POLICY: preserve_source_relationships=true — "
                "keep ALL family, romantic, workplace, and social relationships exactly as written in the English source script."
            )
        return "\n".join(lines)


def load_game_profile(
    game_id: str | None = None,
    profiles_dir: Path | str | None = None,
) -> GameProfile:
    """Load `profiles/<game_id>/story_bible.md` and optional `game_config.json`.
    Falls back safely to generic defaults when `game_id` is omitted or files are absent.
    """
    base_dir = Path(profiles_dir) if profiles_dir is not None else DEFAULT_PROFILES_DIR
    clean_id = (game_id or "").strip()

    if not clean_id or clean_id.lower() in ("default", "generic", "none"):
        return GameProfile(
            game_id="default",
            story_bible_md=DEFAULT_STORY_BIBLE_MD,
            config_data={},
            profile_dir=None,
        )

    prof_dir = (base_dir / clean_id).resolve()
    base_resolved = base_dir.resolve()
    if not prof_dir.is_relative_to(base_resolved):
        raise ValueError(f"Unsafe game_id path traversal rejected: {game_id!r}")

    bible_path = prof_dir / "story_bible.md"
    cfg_path = prof_dir / "game_config.json"

    if not prof_dir.exists() and not bible_path.exists() and not cfg_path.exists():
        raise FileNotFoundError(
            f"Game profile '{clean_id}' not found under {base_resolved}. "
            "Create profiles/<game_id>/story_bible.md (and optional game_config.json) or leave RENYX_GAME_PROFILE unset."
        )

    story_bible_md = bible_path.read_text(encoding="utf-8") if bible_path.exists() else DEFAULT_STORY_BIBLE_MD
    config_data: dict[str, Any] = {}
    if cfg_path.exists():
        loaded = json.loads(cfg_path.read_text(encoding="utf-8"))
        if not isinstance(loaded, dict):
            raise ValueError(f"Invalid JSON object in {cfg_path}")
        config_data = loaded

    return GameProfile(
        game_id=clean_id,
        story_bible_md=story_bible_md,
        config_data=config_data,
        profile_dir=prof_dir,
    )
