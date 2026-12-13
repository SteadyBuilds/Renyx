<div align="center">

# ⚙️ RENYX Engine v3.0

### Multi-game Ren'Py localization pipeline: English → natural urban Romanized Hinglish

![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
![Engine](https://img.shields.io/badge/engine-3.0.0--multi--game-blueviolet)
![Runtime](https://img.shields.io/badge/runtime-Kaggle%2012h%20sessions-20BEFF?logo=kaggle&logoColor=white)
![LLM](https://img.shields.io/badge/LLM-Gemini%20%2B%20Gemma-4285F4?logo=google&logoColor=white)
![Modules](https://img.shields.io/badge/modules-20-success)

<img src="docs/flow.svg" alt="Animated RENYX data flow" width="800">

<sub>👆 Animated flow: one line travelling through the pipeline (green), a flagged line going to repair (red), LLM requests and replies (purple).</sub>

</div>

---

## 📑 Table of Contents

- [✨ Overview](#-overview)
- [🚀 Features](#-features)
- [🏗️ Architecture](#️-architecture)
- [🔄 Per-File Pipeline](#-per-file-pipeline)
- [🛡️ Guard Priorities](#️-guard-priorities)
- [🤖 AI Layer & Resilience](#-ai-layer--resilience)
- [💾 State, Caching & GitHub Layout](#-state-caching--github-layout)
- [⚡ Quick Start](#-quick-start)
- [🎛️ Configuration](#️-configuration)
- [🎮 Game Profiles](#-game-profiles)
- [📊 Outputs & Audit Reports](#-outputs--audit-reports)
- [🔐 Security](#-security)
- [📁 Project Structure](#-project-structure)
- [🗺️ Roadmap](#️-roadmap)

---

## ✨ Overview

RENYX translates Ren'Py `.rpy` scripts into spoken, 22-year-old-urban **Romanized Hinglish** (100% Latin A-Z, no Devanagari), while preserving every `[variable]`, `{tag}`, quote, stage direction and script structure.

It is built for **long unattended runs** on Kaggle (12-hour background sessions), a **free-tier multi-key API pool**, and **multiple games** via plain-English *profiles* instead of hardcoded characters.

| 🎯 Goal | 🧰 How it is achieved |
|---|---|
| Natural voice | Dynamic prompts compiled from each game's `story_bible.md` |
| Grammar correctness | Deterministic Hindi gender / `tu-tum-aap` / ergative `ne` guards + zero-API healers |
| Never corrupt scripts | Tag-parity gatekeeper, final gate reverts to original English on any corruption |
| Survive quotas & outages | 9-key pool, sliding-window RPM/TPM/RPD limiter, split-and-retry, safety-block recovery |
| Resume anywhere | Prompt-hashed partial caches + checkpoint state synced to GitHub |

---

## 🚀 Features

- 🧠 **3-layer AI flow:** Layer 1 Translate → Layer 2 whole-scene Critic → Layer 3 Repair (R1 → R2 → R3 escalation)
- 🧪 **4-priority guard stack:** Structural → Canon → Grammar → Style, always in that order
- 🩹 **Zero-API healers:** regex fixes for `tu→tum`, 1st/2nd-person gender, placeholders, lexicon locks, ergative `ne`, broken verbs and more
- 🔀 **Smart branch diff (Rule 4):** identical `patch.rpy` / `else:` lines are translated once; relation-only deltas get a sibling hint
- 🎭 **Stage directions (Rule SD-1):** `*whisper*` kept verbatim, manner cues like `*slowly*` localized inside `*...*`
- 🔇 **Pre-AI vocal handling:** pure SFX/moans/laughs resolved without spending a single request
- 🧯 **3-stage safety-block recovery:** profile pre-swap → compact Gemma → grammar-typed `<<MASK>>` unmask
- 🔑 **Quota Shield:** per-key/per-model RPM, TPM, RPD tracking with Pacific-midnight daily reset, 429 cooldowns, 5xx backoff, dead-key eviction
- 🕒 **12h session guard:** graceful handoff (partials + state + audits pushed) before Kaggle kills the job
- 🎮 **Multi-game profiles:** characters, genders, register tiers, lexicon locks, relationship policy, all data-driven
- 🔒 **Hardened I/O:** private-repo check, token never in argv or `.git/config`, log redaction, path-traversal and symlink guards

---

## 🏗️ Architecture

```mermaid
flowchart LR
  subgraph T0["Tier 0 · Config"]
    CFG["config.py"]
    PL["renyx_profile_loader.py"]
    CANON["canon.py"]
  end
  subgraph T1["Tier 1 · Parse"]
    PARSE["parser.py"]
    CU["code_unifier.py"]
  end
  subgraph T2["Tier 2 · Pre-AI"]
    VOC["vocals.py"]
    TRI["triage.py"]
  end
  subgraph T3["Tier 3 · Guards"]
    AUD["auditor.py"]
    GS["guards_structural"]
    GC["guards_canon"]
    GG["guards_grammar"]
    GST["guards_style"]
  end
  subgraph T4["Tier 4 · AI"]
    AI["ai_nodes.py"]
    POOL["model.py: key pool"]
    PR["prompts.py"]
  end
  subgraph T5["Tier 5 · Orchestration"]
    ORCH["orchestrator.py"]
    RB["rebuilder.py"]
    ST["storage.py"]
    RUN["run.py"]
  end
  PL --> CFG --> CANON
  RUN --> ORCH
  ORCH --> PARSE --> VOC --> TRI --> AI
  AI --> POOL
  PR --> AI
  ORCH --> AUD --> GS --> GC --> GG --> GST
  ORCH --> RB
  RUN --> ST
  CANON -.-> PARSE
  CANON -.-> AUD
```

| Tier | Module | Responsibility |
|---|---|---|
| 0 | `config.py` | Env vars, paths, `MODEL_SPECS`, session clock, secrets, log redaction, repo-path validation |
| 0 | `renyx_profile_loader.py` | Loads `story_bible.md` + `game_config.json`, computes `prompt_hash` vs `filter_hash` |
| 0 | `canon.py` | Character registry, aliases, homoglyph-safe speaker normalization, placeholders, intimacy detection |
| 1 | `parser.py` | Extracts dialogue/narrator/menu lines, infers addressee & scene presence, smart branch diff |
| 1 | `code_unifier.py` | Strips old audit markers; optional `patch.rpy` variable unification |
| 2 | `vocals.py` | SFX/vocal normalization, censored-asterisk masking, SD-1 validator |
| 2 | `triage.py` | Decides which lines still need translation |
| 3 | `auditor.py` | Runs guard priorities P1→P4 and all deterministic healers |
| 3 | `guards_*.py` | Structural, canon, grammar and style checks (see below) |
| 4 | `ai_nodes.py` | Translate / Critic / Repair dispatch, batch splitting, safety recovery |
| 4 | `model.py` | Key + model pool with proactive quota limiter |
| 4 | `prompts.py` | Compiles the 4 prompts from the active profile; computes prompt hash |
| 5 | `orchestrator.py` | Per-file pipeline controller |
| 5 | `rebuilder.py` | Writes translated text back into the original `.rpy` spans |
| 5 | `storage.py` | Checkpoints, partials, audit reports, GitHub sync/push, ZIP packaging |
| 5 | `run.py` | Entrypoint, skip gates, regression guard, push gate, graceful handoff |

---

## 🔄 Per-File Pipeline

```mermaid
flowchart TD
  A["📥 Read .rpy lossless<br/>BOM + line endings kept"] --> B{"Skip gate?<br/>hash + prompt_hash"}
  B -- skip --> Z["⏭️ Next file"]
  B -- run --> C["🧹 Strip old markers<br/>optional code unify, sha256"]
  C --> D["🔍 parser.extract_items<br/>speakers, addressee, scene, branches"]
  D --> E["🔇 Pre-AI vocals"]
  E --> F["🎯 Triage: English only"]
  F --> G["🌐 L1 Translate"]
  G --> H["🩹 Healers pass 1"]
  H --> I["🧐 L2 Scene Critic"]
  I --> J["🩹 Healers pass 2"]
  J --> K{"🛡️ Guards P1→P4<br/>flags?"}
  K -- yes --> L["🔧 L3 Repair R1→R2→R3"]
  L --> M["🩹 Healers"]
  M --> K
  K -- no --> N["🚦 Final gate<br/>validate, revert to EN if corrupt"]
  N --> O["🧩 Fill deduped branch slots"]
  O --> P["🏗️ rebuild_clean"]
  P --> Q{"failed = 0 and<br/>relationship flags = 0?"}
  Q -- yes --> R["✅ push output/"]
  Q -- no --> S["⚠️ push staging/"]
```

**Skip gate** (`run.should_skip_file`): a file is skipped when source hash, pipeline version, prompt hash and critic setting match the prior run and it was pushed. Files with remaining issues are re-audited up to `RENYX_MAX_REAUDIT_ATTEMPTS`.

**Regression guard:** a new result never overwrites a prior output if it has more failures.

---

## 🛡️ Guard Priorities

Always evaluated in strict order by `auditor.scan_all_priorities`.

| P | Module | Example flags |
|---|---|---|
| 1️⃣ | `guards_structural` | `missing_tag`, `added_tag`, `unbalanced_tag`, `missing_format_spec`, `non_latin_script`, `null_or_sentinel_output`, `slot_shift_length_mismatch` |
| 2️⃣ | `guards_canon` | `banned_global_term`, `intimacy_only_term_outside_intimacy`, `male_only_term_for_female`, `forbidden_kinship_to_mc`, `canon_relation_conflict` |
| 3️⃣ | `guards_grammar` | `tu_to_mc`, `mc_register_to_*`, `female_speaker_masc_verb`, `wrong_addressee_gender_agreement`, `missing_ergative_ne`, `broken_verb_construction` |
| 4️⃣ | `guards_style` | `untranslated_english`, `literary_or_stiff_word`, `english_word_overload`, `copied_alien_english`, `spelled_number_words`, `sd1_*`, `verbose_word_bloat`, various calque flags |

> 💡 **Unknown-gender rule (V3.0 Rule 2):** when a speaker or addressee has `gender: "unknown"`, gender-lock checks and repairs are skipped, so the engine never flips masculine/feminine forms by guesswork.

Relationship flags (`RELATIONSHIP_FLAG_PREFIXES` in `auditor.py`) block a file from the production `output/` folder and send it to `staging/`.

---

## 🤖 AI Layer & Resilience

```mermaid
sequenceDiagram
  autonumber
  participant O as orchestrator
  participant A as ai_nodes
  participant P as Key pool
  participant G as Gemini / Gemma
  participant U as guards
  O->>A: batch of items (translate / repair)
  A->>P: get_available(models, est_tokens)
  P-->>A: key, client, spec (waits if limits are full)
  A->>G: generate_content (JSON)
  G-->>A: JSON list
  A->>U: validate each row (speaker, null, script, tags, shift)
  U-->>A: accepted / rejected
  A-->>O: slot_key to text map + status
```

### 🚦 Dispatch statuses

| Status | Trigger | Recovery |
|---|---|---|
| ✅ `ok` | all rows accepted | continue |
| 🚫 `blocked` | safety / prohibited finish reason | single item → 3-stage recovery; batch → Gemma retry or binary split |
| 📏 `oversized` | token cap (Gemma ≈ 6K) | binary split |
| ✂️ `truncated` | `MAX_TOKENS` | binary split |
| 🧩 `json_failed` | unparseable JSON | split, then record persistently failing slot |
| 🔁 missing rows | rejected by guards | mini-batch retry (4), then single-item retry |

### 🧯 Safety-block recovery (single item)

1. **Stage 1:** profile `stage1_preswap_rules` + canonical placeholder resolve → compact prompt on flash-lite
2. **Stage 2:** compact Gemma recovery prompt
3. **Stage 3:** explicit words masked as grammar-typed `<<M_SG_1>>`, `<<V_ACT_1>>`... → translate → unmask with possessive/adjective gender alignment and Hindi verb collapse
4. Still blocked → the line is left in English and reported in the audit

### 🔑 Quota Shield (`model.py`)

| Mechanism | Behavior |
|---|---|
| RPM / TPM | 62-second sliding window per (key, model) |
| RPD | Persisted per Pacific day; locks until Pacific midnight + 10 min |
| 429 | Daily vs per-minute detected from error text; `retryDelay` honored |
| 5xx | Progressive model blacklist (30s × 2ⁿ, capped at 180s) |
| 401 / 403 | Key evicted for the session |
| All primary keys at RPD | Clean exit for handoff (`EXIT_ON_PRIMARY_RPD_EXHAUSTED`) |

Default models (editable in `config.MODEL_SPECS`):

| Model | Role | Batch | RPM | RPD |
|---|---|---|---|---|
| `gemini-3.5-flash-lite` | Primary translate / critic / repair | 24 | 12 | 490 |
| `gemini-3.8-flash` | R3 escalation repair | 12 | 3 | 18 |
| `gemma-4-26b-a4b-it` | Compact safety recovery fallback | 6 | 4 | 14000 |

---

## 💾 State, Caching & GitHub Layout

```text
GitHub repo (private)
├── scripts/en/                      📥 source .rpy (read only, never written)
└── v3.0-hin/<game_id>/
    ├── output/                      ✅ clean translated files
    ├── staging/                     ⚠️ files with failures / relationship flags
    ├── pipeline_state/
    │   ├── checkpoint_state.json
    │   ├── audit_details_v3_0.json
    │   ├── audit_report_v3_0.json
    │   ├── audit_untranslated.txt
    │   ├── audit_english_overload.txt
    │   ├── audit_relationship_unfixed.txt
    │   ├── source_checksums.json
    │   └── partial_batches/*.json   🔁 resumable per-phase caches
    └── renyx_processed_*.zip       📦 final packages + sha256 manifest
```

- 🧬 **Partial caches** are keyed by `file + phase + pipeline_version + prompt_hash`. Editing a story bible or prompt invalidates only what it should; changing post-AI filters (allowlists, UI exemptions, repo paths) never does.
- 🕒 **Graceful handoff:** on time limit or repeated errors, partials, state and audits are pushed within `RENYX_HANDOFF_BUDGET_SECONDS`.
- 🔁 **Push queue:** failed uploads are retried with limits and synced back into state.

---

## ⚡ Quick Start

**Requirements:** Python 3.10+, `google-genai`, `git`, one or more Gemini API keys, a **private** GitHub repo.

```bash
git clone https://github.com/SteadyBuilds/<your-repo>.git
cd <your-repo>
pip install google-genai
```

**1️⃣ Secrets** (environment variables, or Kaggle Secrets):

```bash
export GEMINI_KEY_1="..."      # up to GEMINI_KEY_9
export GITHUB_TOKEN="..."      # or GH_TOKEN
export RENYX_GITHUB_OWNER="SteadyBuilds"
export RENYX_GITHUB_REPO="<data-repo-name>"
```

**2️⃣ Profile:** copy the templates into `renyx_engine/profiles/<game_id>/` and edit them (see [Game Profiles](#-game-profiles)):

```bash
export RENYX_GAME_PROFILE="<game_id>"
```

**3️⃣ Source scripts:** commit your English `.rpy` files under `scripts/en/` in the data repo.

**4️⃣ Run:**

```bash
python -m renyx_engine.run
```

**5️⃣ Recommended first run, canary mode** (a few files only):

```bash
export RENYX_CANARY_MODE=1
export RENYX_CANARY_FILES="day1.rpy,intro.rpy"   # optional; defaults to first 4 files
python -m renyx_engine.run
```

Install the translated `.rpy` files into the game and delete stale `.rpyc` files (the engine warns if it sees them).

---

## 🎛️ Configuration

### Environment variables

| Variable | Default | Purpose |
|---|---|---|
| `RENYX_GAME_PROFILE` | `default` | Active profile id |
| `RENYX_PROFILES_DIR` | `<package>/profiles` | Profile folder |
| `RENYX_MAX_SESSION_SECONDS` | `40500` (11h15m) | Session budget |
| `RENYX_HANDOFF_BUDGET_SECONDS` | `1200` | Time allowed for final pushes |
| `RENYX_CANARY_MODE` | `0` | Run on a few files into a separate canary tree |
| `RENYX_REQUIRE_CANARY_GATE` | `0` | Block production push until canary passed |
| `RANXY_SKIP_PRIOR_COMPLETED` | `0` | Skip files already clean and pushed |
| `RENYX_SKIP_PRIOR_STAGED` | `0` | Skip files sitting in staging |
| `RENYX_REAUDIT_STAGED` | `0` | Only re-audit staged files |
| `RENYX_MAX_REAUDIT_ATTEMPTS` | `2` | Cap on repeated re-audits |
| `RENYX_MAX_CONSECUTIVE_ERRORS` | `5` | Circuit breaker |
| `RENYX_ENABLE_CRITIC` / `RENYX_ENABLE_R3` | `1` | Toggle Layer 2 / R3 escalation |
| `RENYX_GEMMA_BULK_FALLBACK` | `0` | Allow Gemma for bulk phases |
| `RENYX_EXIT_ON_PRIMARY_RPD_EXHAUSTED` | `1` | Exit cleanly at daily quota |
| `RENYX_TRANSLATE_TEMP` / `RENYX_CRITIC_TEMP` / `RENYX_REPAIR_TEMP` | `0.25` / `0.0` / `0.0` | Sampling temperatures |
| `RENYX_FLASH_LITE_{BATCH,RPM,TPM,RPD}` | see table above | Per-model limits (also for `FLASH_38`, `GEMMA`) |
| `RENYX_ALLOW_PUBLIC_REPO` | `0` | Override the private-repo guard (not recommended) |
| `RENYX_ALLOW_BIBLE_UPGRADE` | `0` | Allow resuming a checkpoint made with another bible version |
| `RENYX_GH_TARGET_SUB`, `_OUTPUT_SUB`, `_STAGING_SUB`, `_STATE_SUB` | from profile | Override repo paths |
| `RENYX_WORK_ROOT` | `/kaggle/working` | Working directory |

---

## 🎮 Game Profiles

A profile is a folder: `profiles/<game_id>/story_bible.md` (plain English) + optional `game_config.json` (deterministic overrides).

**`story_bible.md`** is compiled straight into every prompt: protagonist, character roles, `aap`/`tum`/`tu` hierarchy, terminology.

**`game_config.json`** highlights:

| Key | Purpose |
|---|---|
| `mc_gender` | `male` / `female` / `unknown` (synced with `characters.mc.gender`) |
| `characters` | Per-speaker `role`, `gender`, `register`, `addresses_mc`, `mc_register_to` (`aap`, `tum`, `aap_or_tum`, `tum_or_tu`), `calls_mc`, `notes` |
| `character_aliases` | Alias → canonical id |
| `canonical_placeholders`, `player_alias_placeholders` | Resolve `[x_name]` variables |
| `preserve_source_relationships` | `true` keeps all family/romantic/work relations as written |
| `forbidden_relations`, `forbidden_kinship_terms_to_mc` | Optional explicit overrides |
| `global_banned_terms`, `male_only_terms`, `intimacy_only_terms` | Lexicon locks (clearable with `[]`) |
| `female_banned_male_slang`, `male_banned_exclamations` | Gendered profanity rules |
| `extra_urban_allowlist`, `extra_literary_or_stiff_words` | Style tuning (never invalidates caches) |
| `stage1_preswap_rules` | Regex pre-swaps for blocked lines |
| `branch_policy` | `smart_diff` or `independent` |
| `code_unifier_enabled` | Optional `patch.rpy` variable unification |
| `repo_paths`, `canary_files` | Repo layout and canary list |
| `prompt_overrides` | Extra translate / critic / repair rules |

Any speaker missing from `characters` safely defaults to `gender: "unknown"`.

---

## 📊 Outputs & Audit Reports

| File | Content |
|---|---|
| `audit_report_v3_0.json` | Totals, per-fix counters, and all three problem lists |
| `audit_untranslated.txt` | Lines that failed or fell back to English |
| `audit_english_overload.txt` | Lines with too many English words or alien copies |
| `audit_relationship_unfixed.txt` | Lines with unresolved canon/grammar/SD-1 flags |
| `*_sha256_manifest.json` | Hashes of every file in the packaged ZIPs (≤ 20 MB parts) |

Each line lists `file | slot | line number | flag | speaker: text` for quick triage.

---

## 🔐 Security

- 🔒 Refuses to push to a **public** repo (fails closed if privacy cannot be verified)
- 🔑 GitHub token passed via `GIT_CONFIG_*` env, never in argv or `.git/config`
- 🧽 Logs redact API keys, GitHub tokens, and their URL/Base64 forms
- 🧱 Source directories are never written; `..` traversal and symlinks are rejected
- 🧨 Game text is treated as **untrusted**: prompts carry an explicit injection boundary and branch hints are sanitized
- 📜 Bring your own scripts and respect each game's license and the creators' permissions

---

## 📁 Project Structure

```text
renyx_engine/
├── __init__.py                 # version constants
├── config.py                   # env, paths, model specs, session clock
├── renyx_profile_loader.py    # profile + prompt/filter hashes
├── canon.py                    # character registry & helpers
├── code_unifier.py             # marker stripping, patch var unify
├── parser.py                   # .rpy extraction & addressee inference
├── vocals.py                   # SFX normalization, SD-1
├── triage.py                   # needs-translation check
├── guards_structural.py        # P1
├── guards_canon.py             # P2
├── guards_grammar.py           # P3
├── guards_style.py             # P4
├── auditor.py                  # guard aggregation + healers
├── prompts.py                  # prompt compiler
├── model.py                    # key/model pool & quota limiter
├── ai_nodes.py                 # translate / critic / repair dispatch
├── orchestrator.py             # per-file pipeline
├── rebuilder.py                # write-back
├── storage.py                  # state, partials, GitHub, ZIPs
├── run.py                      # entrypoint
└── profiles/
    └── <game_id>/
        ├── story_bible.md
        └── game_config.json
docs/
└── flow.svg                    # animated flow used in this README
```

---

## 🗺️ Roadmap

- [ ] Unit tests for guards and healers with golden fixtures
- [ ] CI lint + import check
- [ ] Optional second target language profile
- [ ] Per-game profile gallery

---

<div align="center">

**Built by [@steadybuilds](https://github.com/steadybuilds)** · RENYX Engine v3.0.0

</div>
