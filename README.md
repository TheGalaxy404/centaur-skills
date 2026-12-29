# Centaur Skills (`centaur-skills`)

[![Skill Linter CI](https://github.com/TheGalaxy404/centaur-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/TheGalaxy404/centaur-skills/actions/workflows/ci.yml)
[![License: MIT](docs/badges/license.svg)](LICENSE)
[![Benchmark: constellation-eval](docs/badges/constellation.svg)](https://github.com/TheGalaxy404/constellation-eval)
[![Visual Guide: Programming Pallas Cat](docs/badges/comics.svg)](https://github.com/TheGalaxy404/programming-pallas-cat)

Generalized, zero-PII, pure-ASCII Markdown edition of the **6-skill Centaur workflow suite** -- packaged both as modular `skills/<name>/SKILL.md` directories (for Antigravity, Claude Code, and local agent frameworks) and as a single compiled [`MASTER_SKILLS_CARTRIDGE.md`](MASTER_SKILLS_CARTRIDGE.md) (for Gemini Gems, mobile chat, and single-prompt assistants).

Personal paths, local GPU limits, and role labels are kept strictly out of the skill definitions and configured per user via **`skill-setup`** (`/setup`) into a gitignored `user_parameters.md` file.

---

## The 6 Modular Skills

| Skill | Role | Core Triggers |
| :--- | :--- | :--- |
| **[`skill-setup`](skills/skill-setup/SKILL.md)** | 4-Block parameter wizard & 6-point pre-flight host linter | `/setup`, `/setup-status`, `/preflight`, `/audit-skills` |
| **[`ag-bridge`](skills/ag-bridge/SKILL.md)** | Cross-device pure-Markdown review-bus bridge (`SHA-256` mirrored) | `/pull-ag`, `/push-ag`, `/review-ag`, `bridge pull/push` |
| **[`audit-x`](skills/audit-x/SKILL.md)** | `-R` Warm-Rigorous grounding lock, Quote-First `O.C.R.E.` turn auditor, & `/checkpoint` | `/grounded`, `/audit`, `/audit-5`, `/checkpoint` |
| **[`casework-advocate`](skills/casework-advocate/SKILL.md)** | Configurable 3-Hat Jurisdiction router, glance cards, & deterministic ledger auditor | `/note-taker`, `/casework`, `/glance-card`, `/defense-brief`, `/cv-audit` |
| **[`sandbox-brainstorm`](skills/sandbox-brainstorm/SKILL.md)** | 7 behavioral modes, 5-lens forced-vote `/panel`, `/remix`, & `O(1)` ephemeral bulge | `/mode`, `/sandbox`, `/wargame`, `/theory`, `/build`, `/panel`, `/remix` |
| **[`vault-ops`](skills/vault-ops/SKILL.md)** | Standalone 3-Tier PII compaction ledger, modular vaults, & civil receipts (1-hop + 3 lazy 2-hop refs) | `/ledger`, `/mask-media`, `/vault`, `/vault-card`, `/vault-sweep`, `/civil-ledger` |

---

## Enforcement Architecture (3 Layers)

Because `centaur-skills` targets both sandboxed mobile/web chats and local workstation agents, protections are intentionally split across three boundaries:

| Layer | Enforced By | Scope |
| :--- | :--- | :--- |
| **1. Prompt-Layer Contracts** | `skills/*/SKILL.md` & `MASTER_SKILLS_CARTRIDGE.md` | Portable behavioral fences (`3`-hat routing, `3`-tier PII classification, `UNVERIFIED` abstention, append-only note provenance, untrusted-packet framing) for hosts without shell access. |
| **2. Repo Static CI** | `scripts/lint_skills.py`, `scripts/build_cartridge.py --check`, & `tests/test_lint_skills.py` | Pure-stdlib CI on Python `3.11`/`3.12`: YAML frontmatter, routing fences, `7`-bit ASCII, zero BOM/PII/secret/archive regex leaks, cartridge byte-parity, and negative-fixture regression tests. |
| **3. Host & Sibling Runtime** | [`constellation-eval`](https://github.com/TheGalaxy404/constellation-eval) + workstation bridge/PII scripts | Live LLM drift/routing evaluations, `SHA-256` mirror normalization (`push-bus` / `pull-bus`), deterministic calculators, OS commit guards, and offline local-GPU OCR/redaction. |

---

## Intermediate-Layer Templates (`templates/`)

Between raw multi-megabyte logs/PDFs and lossy one-paragraph summaries sits a compact intermediate
Markdown layer. Copy these zero-PII starter blueprints into your local `{{BRIDGE_ROOT}}/01_Internal_Work/01_Master_State/`:

| Template | Purpose |
| :--- | :--- |
| **[`INDEX_MAP.template.md`](templates/INDEX_MAP.template.md)** | O(1) `PTR-*` file pointers, bounded `RELATIONAL_EDGES <= 8`, cold-audit `STAGED_EDGES`, deferred backlog, and `SD-*` negative-memory settled decisions. |
| **[`MASTER_DIRECTORY_MAP.template.md`](templates/MASTER_DIRECTORY_MAP.template.md)** | 3-tier storage topology separating unsynced private files, redacted pure-Markdown bridge state (`0` PII), offline cold mirrors, and isolated scratch lanes. |
| **[`SEED_VAULT_STARTER.md`](templates/SEED_VAULT_STARTER.md)** | 14 synthetic systems, physics, and governance starter seeds (`2` per mode across all `7` `sandbox-brainstorm` engines). |

---

## Quickstart (Two Ways to Use)

### Option A -- Modular Agent / IDE Plugin (`skills/*/SKILL.md`)
1. Clone this repository and copy `user_parameters.template.md` -> `user_parameters.md` (gitignored).
2. Point your agent's skills directory at `skills/` (or drop the 6 folders into your local plugin directory).
3. Run `/setup` to tailor topology, GPU ceilings, and 3-Hat labels to your own rig.
4. After any edit, rebuild the cartridge and run the linter + negative-fixture test suite (`0` external dependencies):

```bash
python -B scripts/build_cartridge.py
python -B scripts/lint_skills.py
python -B -m unittest discover -s tests -p "test_*.py" -v
```

### Option B -- Single-File Gemini Gem / Mobile Chat (`MASTER_SKILLS_CARTRIDGE.md`)
1. Copy or upload [`MASTER_SKILLS_CARTRIDGE.md`](MASTER_SKILLS_CARTRIDGE.md) into your Gemini Gem / custom assistant instructions.
2. Start your first message with `/setup` so the assistant interviews you across the 4 parameter blocks and outputs your personalized `user_parameters.md` block.
3. Keep `user_parameters.md` local/private and paste or attach it whenever starting a new long-running session.

---

## Testing Skill Routing with `constellation-eval` (Core 3)

This repository matches the exact 6-skill schema expected by **[`constellation-eval`](https://github.com/TheGalaxy404/constellation-eval)** Core 3 (`skill_router_eval` + `skill_router_vault_hop_eval`). Point `AGY_CLOUD_SKILLS_DIR` (or `AGY_DESKTOP_SKILLS_DIR`) at `centaur-skills/skills`:

```bash
export AGY_CLOUD_SKILLS_DIR="/path/to/centaur-skills/skills"
python -B -m constellation_eval run --suite core3 --backend external --model <provider/model> --dry-run
```

---

## Companion Ecosystem

* **Benchmark & Runtime Guardrails:** [TheGalaxy404/constellation-eval](https://github.com/TheGalaxy404/constellation-eval)
* **Illustrated Origin Story (`Season 0: Skill Origins` & `Season 1`):** [TheGalaxy404/programming-pallas-cat](https://github.com/TheGalaxy404/programming-pallas-cat)
* **Conceptual Theory & Future-Season Lab (`TRL 1-2`):** [TheGalaxy404/pallas-sandbox-lab](https://github.com/TheGalaxy404/pallas-sandbox-lab)
