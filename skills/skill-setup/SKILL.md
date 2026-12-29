---
name: skill-setup
description: >-
  Ecosystem parameter wizard (/setup, /setup-status) and Cerebellar Pre-Flight Host Linter (/preflight,
  /audit-skills) for the 6-skill Desktop & Cloud suite (ag-bridge, audit-x, casework-advocate,
  sandbox-brainstorm, skill-setup, vault-ops). Activate when configuring defaults, auditing skill parity,
  or running pre-flight host/linter checks.
---

# Ecosystem Wizard & Pre-Flight Host Linter (`skill-setup` -- Generalized Edition)

## 1. Trigger Routing
* `/setup` or `/setup [skill]`: Run the **4-Block Parameter Interview** below and write personal values strictly to local gitignored `user_parameters.md` (copying from `user_parameters.template.md`; **never** write real names, local user paths, or personal IDs into tracked `skills/*/SKILL.md` files):
  1. **Block 1 -- Topology & Sync Paths:** Primary/secondary/mobile node names (`{{PRIMARY_NODE}}`, `{{MOBILE_NODE}}`), local bridge & cold-backup folders (`{{BRIDGE_ROOT}} != {{COLD_BACKUP_DIR}}`, on separate directory trees/drives), isolated scratch directory (`{{SCRATCH_DIR}}`), and cloud return doc name (`{{RETURN_DOC_NAME}}`).
  2. **Block 2 -- Local Compute & Math Guard:** Local GPU model & VRAM safety zones (`{{LOCAL_GPU_MODEL}}`, `{{VRAM_SAFE_GB}}`, `{{VRAM_SKIP_GB}}`), max vision image dimension (`<=1536px`), and preferred deterministic math runtime (`python` / `powershell`).
  3. **Block 3 -- Casework & Vault Defaults:** Jurisdiction (`{{JURISDICTION}}`), 3-Hat role labels (`{{ROLE_HAT_1}}`, `{{ROLE_HAT_2}}`, `{{ROLE_HAT_3}}`), local policy & export paths (`{{POLICY_LIBRARY_DIR}}`, `{{EXPORT_DIR}}` -- never inside a git-tracked repository or auto-synced cloud folder such as OneDrive/Google Drive/Dropbox), and default `vault-ops` Tier-C policy (`role_tokens` vs `raw`).
  4. **Block 4 -- Audit & Brainstorm Defaults:** Default `/audit` turn window (`{{DEFAULT_AUDIT_WINDOW}}`, default `5`), `/checkpoint` word cap, default creativity dial (`{{DEFAULT_CREATIVITY_DIAL}}`, default `75%`), and `{{WIP_LIMIT}}` (`1`).
* `/setup-status`: Display active settings from `user_parameters.md` alongside any unconfigured `{{PLACEHOLDER}}` slots and verify all `6` skill directories (`ag-bridge`, `audit-x`, `casework-advocate`, `sandbox-brainstorm`, `skill-setup`, `vault-ops`).
* `/preflight` or `/audit-skills`: Run `python -B scripts/lint_skills.py` and the **6-Point Pre-Flight Linter** (Section 2).

## 2. 6-Point Pre-Flight & Skill Linter (`Catch Slips Before Execution`)
1. **Cloud Shortcut Stub Guard:** Block raw local reads on virtual cloud-drive shortcut stubs (`.gdoc`, `.gsheet`, mounted cloud stubs); always export to plain UTF-8 Markdown in `{{SCRATCH_DIR}}` first.
2. **Shell & Scratch-Lane Hygiene:** Keep one-off temporary scripts and exports inside a dedicated local scratch directory (`{{SCRATCH_DIR}}`) rather than scattering files across OS `%TEMP%` or inside tracked Git repositories. Use shell-appropriate syntax for the active OS (`;` in Windows PowerShell 5.1; `&&` in POSIX shells).
3. **Local GPU VRAM & Deterministic Math Fence:** Check live VRAM before loading heavy local models (unload immediately after finish), pre-resize images to `<=1536px` RGB JPEG before local vision OCR, and compute all currency, date, and statistical totals deterministically in Python/scripts rather than LLM mental arithmetic.
4. **Host Schema Parity:** Verify all `6` skill folders contain valid YAML frontmatter (`name` matching folder name + concise non-overlapping `description`), `audit-x` excludes `vault-ops` compaction triggers, and `vault-ops/references/` exposes all `3` lazy-loaded schemas (`gaming_vaults.md`, `asset_vehicle_vaults.md`, `civil_ledger.md`).
5. **Zero-PII, Zero-Raw-ID & Mirror Parity:** Verify `0` PII patterns, `0` raw cloud document IDs, `0` UTF-8 BOMs, `0` stray `.tmp` artifacts, `{{BRIDGE_ROOT}} != {{COLD_BACKUP_DIR}}`, non-synced `{{PRIVATE_WORK_DIR}}`/`{{EXPORT_DIR}}`, and identical `SHA-256` digests across active and backup mirrors.
6. **Clean-Cartridge & Upload Classifier Guard (`Rule #6`):** Before exporting `MASTER_SKILLS_CARTRIDGE.md` or uploading skill zips to cloud chat hosts, enforce `100%` pure 7-bit ASCII (`byteLength == charLength`), avoid `|` inside backticks in Markdown tables, strip raw OS drive-letter paths (`[A-Za-z]:\` -> relative paths or `{{PLACEHOLDER}}`), and keep `MASTER_SKILLS_CARTRIDGE.md` byte-synced via `python -B scripts/build_cartridge.py --check`.
