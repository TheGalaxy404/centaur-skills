# Master Directory & Storage Boundary Blueprint (`MASTER_DIRECTORY_MAP.template.md`)

Copy this file to `{{BRIDGE_ROOT}}/01_Internal_Work/01_Master_State/MASTER_DIRECTORY_MAP.md` and
replace placeholder paths via `/setup` in gitignored `user_parameters.md`.

---

## 1. Three-Tier Storage Topology & Privacy Boundary

Separating raw private data, redacted cross-device Markdown state, and ephemeral scratch scripts
prevents cloud-sync lock contention and eliminates accidental PII leaks.

```text
<Workspace Root>/
|
+-- private_local_only/                   [TIER 1: LOCAL-ONLY, NEVER SYNCED, NEVER IN GIT]
|   +-- policies/                         Reference PDFs, handbooks, contracts
|   +-- active_cases/                     Unredacted personal records & original screenshots
|   +-- exports/                          Redacted print-ready output briefs
|
+-- bridge/                               [TIER 2: REDACTED PURE-MARKDOWN SYNC BRIDGE (0 PII)]
|   +-- 01_Internal_Work/
|       +-- 01_Master_State/
|       |   +-- INDEX_MAP.md              O(1) pointers, relational edges, settled decisions
|       |   +-- MASTER_DIRECTORY_MAP.md   This topology map
|       |   +-- SEED_VAULT_MASTER.md      Starter brainstorm seeds
|       |   +-- user_parameters.md        Local parameter sheet (ALWAYS gitignored)
|       +-- 02_Review_Bus/
|       |   +-- AG_to_Gemini_Latest.md    Forward handoff packet (4-Block schema)
|       |   +-- Gemini_to_AG_Latest.md    Ingested return packet (exported from cloud doc)
|       +-- 03_Skills_Registry/           Optional synced modular SKILL.md copies (0 PII)
|       +-- 05_Vault_Inbox/               Plain-Markdown DELTA_*.md compaction cards
|           +-- processed/                Archived ingested deltas
|
+-- backup/                               [TIER 3A: OFFLINE COLD MIRROR (SHA-256 PARITY)]
|   +-- bridge/                           Byte-identical mirror of bridge/
|
+-- scratch/                              [TIER 3B: ISOLATED EXECUTION LANE (PTR-EXEC-01)]
    +-- temp/                             One-off scripts, exported cloud .md files, OCR crops
```

---

## 2. Boundary Rules & Parity Contracts

| Tier | Cloud Sync Allowed? | Raw PII Allowed? | Format & Integrity Contract |
| :--- | :---: | :---: | :--- |
| **Tier 1 (`private_local_only/`)** | **No** (local disk + encrypted offline backup only) | Yes | Original PDFs/images preserved read-only; never committed to Git. |
| **Tier 2 (`bridge/`)** | **Yes** (plain `.md` only) | **No (`0 PII`)** | Pure 7-bit ASCII, UTF-8 no BOM, `0` `.gdoc`/`.gsheet` shortcut stubs, `0` raw cloud doc IDs. |
| **Tier 3A (`backup/bridge/`)** | **No** (separate physical/local drive preferred) | **No (`0 PII`)** | Verified `SHA-256` byte-parity after every `/push-ag`, `/pull-ag`, or `/vault-sweep`. |
| **Tier 3B (`scratch/temp/`)** | **No** | Ephemeral only | Disposable staging area; clean temp files after task completion; never pollute OS `%TEMP%` or Git repos. |

---

## 3. Code Repositories (Outside Cloud-Synced Folders)

Keep active Git repositories (`constellation-eval/`, `centaur-skills/`, etc.) outside cloud-synced
folders so `.git` index files, virtual environments (`.venv/`), and evaluation logs (`logs/*.eval`)
never contend with cloud file-sync locks.
