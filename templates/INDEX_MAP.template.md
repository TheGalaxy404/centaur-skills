# Master Pointer & Convergence Index (`INDEX_MAP.template.md`)

Copy this file to `{{BRIDGE_ROOT}}/01_Internal_Work/01_Master_State/INDEX_MAP.md` (keep personal
instances local/private; never commit populated personal indexes to a public repository).

This intermediate-layer file sits between raw multi-megabyte logs/PDFs and over-distilled summaries:
it preserves O(1) file pointers, cross-domain invariants, staged rule proposals, and settled negative
decisions without bloating active chat context.

---

## 1. Fast-Lookup Pointer Registry (`PTR-*`)

Use stable pointer IDs so agents jump directly to the authoritative file or section instead of
re-scanning whole directories.

| Pointer ID | Target Path (Relative or Parameterized) | Scope / Purpose | Write Policy |
| :--- | :--- | :--- | :--- |
| `PTR-EXEC-01` | `{{SCRATCH_DIR}}/` | Isolated scratch lane for one-off scripts and exported cloud docs | Read/Write (ephemeral) |
| `PTR-BUS-01` | `{{BRIDGE_ROOT}}/01_Internal_Work/02_Review_Bus/` | Latest forward (`AG_to_Gemini_Latest.md`) and return bus packets | Append / Mirror (`SHA-256`) |
| `PTR-MAP-01` | `{{BRIDGE_ROOT}}/01_Internal_Work/01_Master_State/MASTER_DIRECTORY_MAP.md` | 3-tier storage topology and air-gap privacy boundaries | Read-Mostly |
| `PTR-VAULT-01` | `{{BRIDGE_ROOT}}/01_Internal_Work/05_Vault_Inbox/` | Pending plain-Markdown `DELTA_*.md` vault compaction cards | Ingest & Archive |
| `PTR-SEEDS-01` | `{{BRIDGE_ROOT}}/01_Internal_Work/01_Master_State/SEED_VAULT_MASTER.md` | Curated starting seeds for `sandbox-brainstorm` `/mode` sessions | Write in `/mode` only |

---

## 2. Cross-Domain Relational Edges & Staged Promotion Gate (`#47`)

### 2.1 Active Cross-Domain Strings (`RELATIONAL_EDGES` -- Cap `<= 8`, `READ-ONLY` in Strict Modes)

Keep only verified, instance-free rules that bridge two separate documents or subsystems and prevent
expensive re-reads.

| Edge ID | Linked Domains | Verified Invariant / Guard Rule | Unused Counter |
| :--- | :--- | :--- | :---: |
| `EDGE-01` | `Local Compute <-> Eval Runner` | `[Guard]` Right-size context and chunk batch size before long GPU runs; unload between chunks to prevent OS virtual-commit drift. | `0` |
| `EDGE-02` | `Policy Docs <-> Verification Gate` | `[Guard]` Tier-1 hard physical/statutory floors supersede Tier-3 informal notes; require verbatim substring grounding for Tier-2 fact updates. | `0` |

### 2.2 Staged Candidate Edges (`STAGED_EDGES` -- Cap `<= 3`, `routingAuthority = 0` Until Cold `/audit`)

During active execution, never mutate Section `2.1` directly. Stage candidate cross-domain rules here
with zero routing authority until a cold `/audit` pass verifies accuracy and token-savings value.

| Staged ID | Proposed Rule (Instance-Free) | Source Receipt | Audit Verdict |
| :--- | :--- | :--- | :--- |
| *(empty)* | *(Stage new cross-doc rules here during execution; promote or prune on `/audit`)* | `--` | `PENDING` |

### 2.3 Parked `5%` Open Loops (`PARKED_5PCT_SEEDS` -- `OFF` in Strict / Casework Modes)

Surface a 1-line unpark hook in creative/build modes ONLY when a prompt naturally hits `>= 2 of 3`
root concepts below. Force `OFF` during audits and strict casework.

| Seed ID | 3 Root Concepts (`>= 2/3` Trigger) | Compact Question / Hypothesis |
| :--- | :--- | :--- |
| `S-01` | `pointer-index`, `sqlite`, `latency` | Test whether an indexed SQLite lookup table outperforms in-memory JSON postings beyond 10,000 pages. |

---

## 3. Consolidated Deferred Backlog (Zero-Loss Queue)

Track parked engineering, documentation, and workflow tasks by domain so active sessions stay at
`WIP Limit = 1` without dropping open threads.

| Track | Item | Status | Trigger / Prerequisite |
| :--- | :--- | :--- | :--- |
| `Eval` | Run cloud-frontier cross-family parity check (`core0`) | `DEFERRED` | API key configured in gitignored `.env` |
| `Skills` | Add domain-specific specialty cartridge under `packs/` | `BACKLOG` | Synthetic rules + `>= 5` canaries authored |
| `Tooling` | Verify cold-backup `SHA-256` mirror script on secondary OS | `BACKLOG` | Secondary workstation setup |

---

## 4. Settled Decisions (`SD-01..SD-04` -- Negative-Memory Guard)

Do NOT re-pitch, re-debate, or silently revert settled ground unless new primary evidence explicitly
falsifies the original constraint.

| Decision ID | Settled Choice | Rejected Alternative & Reason |
| :--- | :--- | :--- |
| `SD-01` | Plain UTF-8 7-bit ASCII Markdown across the shared review bus | Raw cloud shortcut stubs (`.gdoc`/`.gsheet`) -- empty pointers break local readers and hash parity. |
| `SD-02` | Deterministic scripts (Python / shell) for all currency, date, and hash math | LLM mental arithmetic -- prone to silent rounding and off-by-one drift across long turns. |
| `SD-03` | Explicit user-triggered pull/push/sweep commands only | Unattended background polling daemons -- unnecessary token burn, lock contention, and silent drift risk. |
| `SD-04` | Strict `0 PII` boundary across all cloud-synced and Git-tracked directories | Mixing raw personal documents into shared folders -- creates irreversible sync/repo leak surface. |
