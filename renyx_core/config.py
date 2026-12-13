"""Tier 0: Configuration, active game profile wiring, session clock, secret management,
universal log redaction, path-overlap guards, and canary isolation.
[ZAYNIX Engine v3.0.0 — Multi-Game Localization Pipeline]
"""
import base64
import os
import posixpath
import re
import time
import urllib.parse
from datetime import datetime, timezone, timedelta
from pathlib import Path

from . import ENGINE_BUILD, PIPELINE_VERSION, STORY_BIBLE_VERSION
from .zaynix_profile_loader import GameProfile, load_game_profile

try:
    from kaggle_secrets import UserSecretsClient
except Exception:
    UserSecretsClient = None

GAME_PROFILE_ID = os.environ.get("ZAYNIX_GAME_PROFILE", "default").strip() or "default"
PROFILES_DIR = Path(os.environ.get("ZAYNIX_PROFILES_DIR", str(Path(__file__).resolve().parent / "profiles"))).resolve()

ALLOW_BIBLE_UPGRADE = os.environ.get("ZAYNIX_ALLOW_BIBLE_UPGRADE", "0").strip().lower() in ("1", "true", "yes")
MAX_CONSECUTIVE_FILE_ERRORS = int(os.environ.get("ZAYNIX_MAX_CONSECUTIVE_ERRORS", "5"))
REQUIRE_CANARY_GATE = os.environ.get("ZAYNIX_REQUIRE_CANARY_GATE", "0").strip().lower() in ("1", "true", "yes")
FORCE_REAUDIT_FLAGGED = True
SKIP_PRIOR_COMPLETED = os.environ.get("ZAYNIX_SKIP_PRIOR_COMPLETED", "0").strip().lower() in ("1", "true", "yes")
SKIP_PRIOR_STAGED = os.environ.get("ZAYNIX_SKIP_PRIOR_STAGED", "0").strip().lower() in ("1", "true", "yes")
REAUDIT_STAGED = os.environ.get("ZAYNIX_REAUDIT_STAGED", "0").strip().lower() in ("1", "true", "yes")
EXIT_ON_PRIMARY_RPD_EXHAUSTED = os.environ.get("ZAYNIX_EXIT_ON_PRIMARY_RPD_EXHAUSTED", "1").strip().lower() in ("1", "true", "yes")
MAX_REAUDIT_ATTEMPTS = int(os.environ.get("ZAYNIX_MAX_REAUDIT_ATTEMPTS", "2"))

# Deterministic temperatures by default
TRANSLATE_TEMPERATURE = float(os.environ.get("ZAYNIX_TRANSLATE_TEMP", "0.25"))
CRITIC_TEMPERATURE    = float(os.environ.get("ZAYNIX_CRITIC_TEMP", "0.0"))
REPAIR_TEMPERATURE    = float(os.environ.get("ZAYNIX_REPAIR_TEMP", "0.0"))
REPAIR_R3_TEMPERATURE = float(os.environ.get("ZAYNIX_REPAIR_R3_TEMP", "0.25"))

# Safety & push controls
ALLOW_PUBLIC_REPO = os.environ.get("ZAYNIX_ALLOW_PUBLIC_REPO", "0").strip().lower() in ("1", "true", "yes")
MIDFILE_PARTIAL_SYNC_EVERY_N_BATCHES = int(os.environ.get("ZAYNIX_PARTIAL_SYNC_BATCHES", "10"))
MAX_LOG_BYTES = 18 * 1024 * 1024  # Safely below GitHub's 24 MB Contents API cap

# 12-hour Kaggle background session guard (11h 15m default)
MAX_SESSION_SECONDS = int(os.environ.get("ZAYNIX_MAX_SESSION_SECONDS", str(11 * 3600 + 15 * 60)))
HANDOFF_BUDGET_SECONDS = int(os.environ.get("ZAYNIX_HANDOFF_BUDGET_SECONDS", str(20 * 60)))
LIVE_SYNC_EVERY_N_FILES = 10
SESSION_START_TS: float | None = None
SESSION_DEADLINE: float | None = None


class SessionTimeLimitReached(Exception):
    """Raised cleanly when approaching Kaggle's 12-hour background session limit."""
    pass


def init_session_clock(max_seconds: int | None = None) -> None:
    global SESSION_START_TS, SESSION_DEADLINE
    budget = MAX_SESSION_SECONDS if max_seconds is None else max_seconds
    SESSION_START_TS = time.time()
    SESSION_DEADLINE = (SESSION_START_TS + budget) if budget and budget > 0 else None


def session_remaining_seconds() -> float | None:
    if SESSION_DEADLINE is None:
        return None
    return max(0.0, SESSION_DEADLINE - time.time())


def check_session_time_budget(margin_sec: float = 0.0) -> None:
    if SESSION_DEADLINE is not None and time.time() >= (SESSION_DEADLINE - margin_sec):
        elapsed_min = (time.time() - (SESSION_START_TS or time.time())) / 60.0
        raise SessionTimeLimitReached(
            f"Graceful time budget reached after {elapsed_min:.1f} min (margin={margin_sec}s)."
        )


IST = timezone(timedelta(hours=5, minutes=30))
SESSION_STAMP = datetime.now(IST).strftime("%Y%m%d_%H%M%S")

CANARY_MODE = os.environ.get("ZAYNIX_CANARY_MODE", "0").strip().lower() in ("1", "true", "yes")
DEFAULT_CANARY_FILES: tuple[str, ...] = ()

WORK_ROOT    = Path(os.environ.get("ZAYNIX_WORK_ROOT", "/kaggle/working")).resolve()
INPUT_ROOT   = Path("/kaggle/input")
WORK_IN_ROOT = WORK_ROOT / "input"
WORK_UP_ROOT = WORK_ROOT / "uploads"
SRC_ROOT     = WORK_ROOT / "staged_source_v3_0"
DST_ROOT     = WORK_ROOT / ("v3_0_canary_output" if CANARY_MODE else "v3_0_output")
STATE_DIR    = WORK_ROOT / ("v3_0_canary_state" if CANARY_MODE else "v3_0_pipeline_state")
LOG_PATH     = STATE_DIR / f"pipeline_run_{SESSION_STAMP}.log"
STATE_PATH   = STATE_DIR / "checkpoint_state.json"
PARTIAL_DIR  = STATE_DIR / "partial_batches"
PUSH_QUEUE_PATH = STATE_DIR / "push_queue.json"
SOURCE_MANIFEST_PATH = STATE_DIR / "source_checksums.json"
AUDIT_DETAILS_PATH   = STATE_DIR / "audit_details_v3_0.json"

AUDIT_JSON_PATH         = STATE_DIR / "audit_report_v3_0.json"
AUDIT_UNTRANSLATED_PATH = STATE_DIR / "audit_untranslated.txt"
AUDIT_OVERLOAD_PATH     = STATE_DIR / "audit_english_overload.txt"
AUDIT_REL_UNFIXED_PATH  = STATE_DIR / "audit_relationship_unfixed.txt"

GH_INPUT_DIR       = WORK_ROOT / "gh_repo_v3_0"
GH_TARGET_SUB      = "scripts/en"
GH_TARGET_FALLBACK = "scripts"
_GH_PREFIX         = "v3.0-hin/canary" if CANARY_MODE else "v3.0-hin"
GH_OUTPUT_SUB      = f"{_GH_PREFIX}/output"
GH_STAGING_SUB     = f"{_GH_PREFIX}/staging"
GH_STATE_SUB       = f"{_GH_PREFIX}/pipeline_state"
GH_ZIP_SUB         = _GH_PREFIX

ACTIVE_PROFILE: GameProfile = load_game_profile(GAME_PROFILE_ID, profiles_dir=PROFILES_DIR)


def _apply_profile_paths(profile: GameProfile) -> None:
    """Bind GitHub repo paths and optional canary defaults from active profile + env overrides."""
    global GH_TARGET_SUB, GH_TARGET_FALLBACK, _GH_PREFIX, GH_OUTPUT_SUB, GH_STAGING_SUB, GH_STATE_SUB, GH_ZIP_SUB, DEFAULT_CANARY_FILES
    rp = profile.config.get("repo_paths") or {}
    vendor = profile.source_port_vendor

    # bozzu only appears when explicitly set via source_port_vendor="bozzu" or explicit repo_paths
    if rp.get("target_sub"):
        default_target = str(rp["target_sub"]).strip("/")
    elif vendor == "bozzu":
        default_target = "bozzu_eng/x-game/x-scripts"
    else:
        default_target = "scripts/en"

    if rp.get("target_fallback"):
        default_fallback = str(rp["target_fallback"]).strip("/")
    elif vendor == "bozzu":
        default_fallback = "bozzu_eng"
    else:
        default_fallback = "scripts"

    base_prefix = str(rp.get("output_prefix") or "v3.0-hin").strip("/")
    if profile.game_id and profile.game_id != "default" and not rp.get("output_prefix"):
        base_prefix = f"v3.0-hin/{profile.game_id}"

    GH_TARGET_SUB = os.environ.get("ZAYNIX_GH_TARGET_SUB", "").strip("/") or default_target
    GH_TARGET_FALLBACK = os.environ.get("ZAYNIX_GH_TARGET_FALLBACK", "").strip("/") or default_fallback
    _GH_PREFIX = f"{base_prefix}/canary" if CANARY_MODE else base_prefix

    out_leaf = str(rp.get("output_sub") or f"{_GH_PREFIX}/output").strip("/")
    stg_leaf = str(rp.get("staging_sub") or f"{_GH_PREFIX}/staging").strip("/")
    st_leaf = str(rp.get("state_sub") or f"{_GH_PREFIX}/pipeline_state").strip("/")
    zip_leaf = str(rp.get("zip_sub") or _GH_PREFIX).strip("/")

    GH_OUTPUT_SUB = os.environ.get("ZAYNIX_GH_OUTPUT_SUB", "").strip("/") or out_leaf
    GH_STAGING_SUB = os.environ.get("ZAYNIX_GH_STAGING_SUB", "").strip("/") or stg_leaf
    GH_STATE_SUB = os.environ.get("ZAYNIX_GH_STATE_SUB", "").strip("/") or st_leaf
    GH_ZIP_SUB = os.environ.get("ZAYNIX_GH_ZIP_SUB", "").strip("/") or zip_leaf

    canary_list = profile.config.get("canary_files") or []
    DEFAULT_CANARY_FILES = tuple(str(x).strip() for x in canary_list if str(x).strip())


def reload_game_profile(game_id: str | None = None, profiles_dir: Path | str | None = None) -> GameProfile:
    """Load or switch the active GameProfile and refresh derived repo paths."""
    global GAME_PROFILE_ID, ACTIVE_PROFILE
    target_id = (game_id if game_id is not None else GAME_PROFILE_ID).strip() or "default"
    GAME_PROFILE_ID = target_id
    ACTIVE_PROFILE = load_game_profile(target_id, profiles_dir=profiles_dir or PROFILES_DIR)
    _apply_profile_paths(ACTIVE_PROFILE)
    return ACTIVE_PROFILE


_apply_profile_paths(ACTIVE_PROFILE)

SDK_DIR    = WORK_ROOT / "renpy-8.3.7-sdk"
UNRPYC_DIR = WORK_ROOT / "unrpyc"
PY_BIN     = f"{SDK_DIR}/lib/py3-linux-x86_64/python"

GITHUB_OWNER         = os.environ.get("ZAYNIX_GITHUB_OWNER", "theHacker-tech").strip()
GITHUB_REPO          = os.environ.get("ZAYNIX_GITHUB_REPO", "kaggle_files_receiver").strip()
GITHUB_BRANCH        = os.environ.get("ZAYNIX_GITHUB_BRANCH", "main").strip()
GITHUB_MAX_API_BYTES = 24 * 1024 * 1024

# 9-Key Quota-Shield Pool: Per-project client-side RPM/TPM/RPD ceilings + RPD-halving batch sizes
MODEL_SPECS = [
    {
        "name": "gemini-3.5-flash-lite",
        "batch_size": int(os.environ.get("ZAYNIX_FLASH_LITE_BATCH", "24")),
        "max_input_tokens": 180000,
        "rpm_limit": int(os.environ.get("ZAYNIX_FLASH_LITE_RPM", "12")),
        "tpm_limit": int(os.environ.get("ZAYNIX_FLASH_LITE_TPM", "200000")),
        "rpd_limit": int(os.environ.get("ZAYNIX_FLASH_LITE_RPD", "490")),
    },
    {
        "name": "gemini-3.8-flash",
        "batch_size": int(os.environ.get("ZAYNIX_FLASH_38_BATCH", "12")),
        "max_input_tokens": 180000,
        "rpm_limit": int(os.environ.get("ZAYNIX_FLASH_38_RPM", "3")),
        "tpm_limit": int(os.environ.get("ZAYNIX_FLASH_38_TPM", "200000")),
        "rpd_limit": int(os.environ.get("ZAYNIX_FLASH_38_RPD", "18")),
    },
    {
        "name": "gemma-4-26b-a4b-it",
        "batch_size": int(os.environ.get("ZAYNIX_GEMMA_BATCH", "6")),
        "max_input_tokens": 6000,
        "rpm_limit": int(os.environ.get("ZAYNIX_GEMMA_RPM", "4")),
        "tpm_limit": int(os.environ.get("ZAYNIX_GEMMA_TPM", "12500")),
        "rpd_limit": int(os.environ.get("ZAYNIX_GEMMA_RPD", "14000")),
    },
]

MAX_RETRY          = 5
MAX_GLOBAL_WAIT    = 180
MODEL_COOLDOWN_503 = int(os.environ.get("ZAYNIX_MODEL_COOLDOWN_503", "30"))
QUOTA_COOLDOWN_SEC = 3600
MAX_OUTPUT_TOKENS  = 8192
REQUEST_TIMEOUT_MS = int(os.environ.get("ZAYNIX_REQUEST_TIMEOUT_MS", "45000"))
INTER_BATCH_DELAY  = float(os.environ.get("ZAYNIX_INTER_BATCH_DELAY", "1.0"))
CONTEXT_RADIUS     = 8
CRITIC_CHUNK_SIZE  = int(os.environ.get("ZAYNIX_CRITIC_CHUNK_SIZE", "32"))
REPAIR_R1_BATCH_SIZE = int(os.environ.get("ZAYNIX_REPAIR_R1_BATCH", "10"))
REPAIR_R2_BATCH_SIZE = int(os.environ.get("ZAYNIX_REPAIR_R2_BATCH", "6"))
ENABLE_REPAIR_R3_ESCALATION = os.environ.get("ZAYNIX_ENABLE_R3", "1").strip().lower() not in ("0", "false", "no")
ENABLE_SCENE_CRITIC = os.environ.get("ZAYNIX_ENABLE_CRITIC", "1").strip().lower() not in ("0", "false", "no")
GEMMA_BULK_FALLBACK = os.environ.get("ZAYNIX_GEMMA_BULK_FALLBACK", "0").strip().lower() in ("1", "true", "yes")


def _load_optional_secret(name: str) -> str:
    env_val = os.environ.get(name, "").strip()
    if env_val:
        return env_val
    if UserSecretsClient is None:
        return ""
    try:
        return (UserSecretsClient().get_secret(name) or "").strip()
    except Exception:
        return ""


API_KEYS: list[str] = []
GITHUB_TOKEN: str = ""


def refresh_secrets() -> None:
    global API_KEYS, GITHUB_TOKEN
    raw = [_load_optional_secret(f"GEMINI_KEY_{i}") for i in (4, 5, 6, 7, 8, 9, 1, 2, 3)]
    API_KEYS = [k for k in raw if k]
    GITHUB_TOKEN = _load_optional_secret("GITHUB_TOKEN") or _load_optional_secret("GH_TOKEN")


refresh_secrets()

# Universal secret redaction patterns
_SECRET_PATTERNS = [
    re.compile(r"AIza[0-9A-Za-z_\-]{20,}"),
    re.compile(r"gh[pousr]_[0-9A-Za-z]{20,}"),
    re.compile(r"github_pat_[0-9A-Za-z_]{20,}"),
    re.compile(r"(x-access-token:)[^@\s'\"]+", re.IGNORECASE),
    re.compile(r"(Authorization:\s*(?:Bearer|Basic|token)\s+)[^\s'\"]+", re.IGNORECASE),
]


def redact_secrets(text: str) -> str:
    """Scrub raw, Base64-encoded, and URL-encoded API keys/GitHub tokens before logging."""
    s = str(text)
    for secret in (*API_KEYS, GITHUB_TOKEN):
        if secret and len(secret) >= 6:
            s = s.replace(secret, "<REDACTED>")
            url_enc = urllib.parse.quote(secret, safe="")
            if url_enc != secret:
                s = s.replace(url_enc, "<REDACTED>")
            b64_raw = base64.b64encode(secret.encode("utf-8")).decode("ascii")
            s = s.replace(b64_raw, "<REDACTED>")
            b64_git = base64.b64encode(f"x-access-token:{secret}".encode("utf-8")).decode("ascii")
            s = s.replace(b64_git, "<REDACTED>")
    for pat in _SECRET_PATTERNS:
        if pat.groups >= 1:
            s = pat.sub(r"\1<REDACTED>", s)
        else:
            s = pat.sub("<REDACTED>", s)
    return s


def normalize_safe_repo_path(p: str) -> str:
    """Normalize a GitHub repo path and reject any '..' traversal or empty segments."""
    raw = str(p or "").strip().replace("\\", "/")
    parts = [seg for seg in raw.split("/") if seg and seg != "."]
    if not parts or any(seg == ".." for seg in parts):
        raise ValueError(f"Unsafe or empty repo path (traversal/empty): {p!r}")
    norm = posixpath.normpath("/".join(parts)).strip("/")
    if not norm or norm == "." or norm.startswith(".."):
        raise ValueError(f"Unsafe repo path after normalization: {p!r}")
    return norm


def validate_repo_paths() -> None:
    """Ensure source, output, staging, and state repo paths are traversal-free and strictly disjoint."""
    src_paths = [normalize_safe_repo_path(GH_TARGET_SUB), normalize_safe_repo_path(GH_TARGET_FALLBACK)]
    out_paths = [normalize_safe_repo_path(GH_OUTPUT_SUB), normalize_safe_repo_path(GH_STAGING_SUB), normalize_safe_repo_path(GH_STATE_SUB)]
    for sp in src_paths:
        for op in out_paths:
            if op == sp or op.startswith(sp + "/") or sp.startswith(op + "/"):
                raise ValueError(
                    f"Unsafe repo path overlap detected: output/state '{op}' overlaps source '{sp}'!"
                )
    for i in range(len(out_paths)):
        for j in range(i + 1, len(out_paths)):
            a, b = out_paths[i], out_paths[j]
            if a == b or a.startswith(b + "/") or b.startswith(a + "/"):
                raise ValueError(
                    f"Unsafe repo path overlap detected among output/staging/state: '{a}' vs '{b}'!"
                )


def get_genai_sdk_version() -> str:
    """Return installed google-genai SDK version for checkpoint provenance."""
    try:
        import importlib.metadata as _md
        return _md.version("google-genai")
    except Exception:
        try:
            from google import genai as _g
            return str(getattr(_g, "__version__", "unknown"))
        except Exception:
            return "not-installed"


def ensure_dir(p: Path) -> None:
    p.mkdir(parents=True, exist_ok=True)


def now_ist() -> str:
    return datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S IST")


def log(msg: str) -> None:
    ensure_dir(STATE_DIR)
    safe_msg = redact_secrets(msg)
    line = f"[{now_ist()}] {safe_msg}"
    print(line, flush=True)
    if LOG_PATH.exists() and LOG_PATH.stat().st_size >= MAX_LOG_BYTES:
        return
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(line + "\n")
