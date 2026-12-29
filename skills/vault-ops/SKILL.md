---
name: vault-ops
description: >-
  Structured personal record, vault authoring, and compaction engine (/vault, /vault-card, /vault-sweep,
  /ledger, /mask-media, /civil-ledger). Activate for creating or updating Gaming, Vehicle, or Hardware
  markdown vaults, compacting screenshot bursts, logs, or PDFs into scalar ledgers, or organizing
  non-employment civil, vehicle-insurance, warranty, and consumer receipts. Never hijack workplace,
  HR, union, or payslip disputes (casework-advocate), AI turn/code audits (audit-x), or bridge syncs
  (ag-bridge).
---

# Structured Vault, Compaction & Civil-Ledger Engine (`vault-ops` -- Generalized Edition)

*Configure `{{VAULT_ROOT}}`, `{{VAULT_INBOX_DIR}}`, `{{SCREENSHOTS_DIR}}`, and default `{{TIER_C_POLICY}}` via `/setup` in `user_parameters.md`.*

## 1. Standalone Defaults & Hop Budget (`0` Cross-Skill Dependencies)
* **Self-Standing Rule:** Executes end-to-end with zero runtime reliance on `ag-bridge`, `audit-x`, `casework-advocate`, `sandbox-brainstorm`, or `skill-setup`. If `user_parameters.md` or `INDEX_MAP.md` is absent, use built-in defaults (`strict_zero_pii`, `tier_c: role_tokens`, `05_Vault_Inbox/`, `target_ptr: UNINDEXED_NEW`).
* **1-Hop Fast Lane:** `/ledger`, `/mask-media`, `/vault-sweep`, the 3-Tier Identifier Matrix, and the `05_Vault_Inbox/` delta contract run directly from this root file.
* **2-Hop Domain Schemas (Read Only When Triggered):** Load `references/gaming_vaults.md` for `/vault` or `/vault-card` gaming records, `references/asset_vehicle_vaults.md` for PC/hardware/vehicle maintenance logs, and `references/civil_ledger.md` for `/civil-ledger` consumer/insurance/warranty records. Never over-fetch unrelated reference schemas.

## 2. Trigger Routing & Jurisdictional Fence
* `/ledger` or `/mask-media`: Compact raw `IMAGE_BURST`, `EVAL_LOG`, `DOC_PDF`, or `CHAT_THREAD` inputs into a plain-Markdown `Compaction Ledger` (Section 4). On local workstations with vision OCR, pre-resize images to `<=1536px` RGB JPEG (honoring GPU VRAM ceilings and unloading immediately) before emitting verified scalars.
* `/vault` or `/vault-card`: Author a new modular `.md` vault or append a structured card using the matching `references/*.md` schema; run deterministic script arithmetic for totals and mirror cleanly to `{{COLD_BACKUP_DIR}}` with `SHA-256` verification.
* `/vault-sweep`: Scan `{{VAULT_INBOX_DIR}}` (default `05_Vault_Inbox/`) for plain `.md` `DELTA_*.md` packets, verify `delta_id` idempotency, pure 7-bit ASCII, `0` BOM, and `0` Tier-A PII, fold into canonical mirrors, and archive processed deltas to `05_Vault_Inbox/processed/`. Never run unattended background polling daemons.
* `/civil-ledger`: Load `references/civil_ledger.md` for non-employment vehicle insurance, warranty, supplier, tenancy, or consumer receipt ledgers and statutory/contractual clocks. **Hard Fence:** Route employer, HR, union, payslip, or CV tasks strictly to `casework-advocate`; route prior-turn/code/`.eval` cold audits to `audit-x`; route bridge syncs (`/pull-ag`, `/push-ag`) to `ag-bridge`.

## 3. 3-Tier Identifier & Privacy Matrix
* **Tier A -- Hard-Scrubbed Everywhere (Synced Drive, Bridge, Chat):** Real legal names, home addresses, postcodes, phone/mobile numbers, email addresses, vehicle registration plates (`[VEH_A]`), policy/claim/order numbers, device serial numbers, store/branch numbers, raw cloud IDs, friend-list names, and match-graph-linkable personal account/game handles (tokenize as `[OPERATOR]`).
* **Tier B -- Preserved Flavour & Metrics (Default Keep):** Non-unique cosmetic titles/epithets, build names, item/augment/hardware model names, verbatim non-PII chat quotes, and ALL exact verified numeric metrics (dates, totals, KDA ratios, temperatures, mileages, percentages). Never invent or round away verified numbers; for **public** fixtures, avoid combining exact timestamps, rare penny-exact amounts, and role metadata into unique indirect quasi-identifiers.
* **Tier C -- Lobby Strangers (`tier_c_policy`: `role_tokens` default, `raw` opt-in):** Default random lobby handles to neutral role tokens (`[ALLY_ROLE]`, `[ENEMY_ROLE]`) on match-indexed multiplayer games to prevent match-graph re-identification; keep `raw` handles only when explicitly requested (`tier_c_policy: raw`) or on non-indexed co-op modes.

## 4. Plain-Markdown Compaction Ledger & Delta-Card Contract
Emit `/ledger` and `/mask-media` outputs using plain Markdown headings:

```markdown
### Compaction Ledger
- Source-Class: IMAGE_BURST | EVAL_LOG | DOC_PDF | CHAT_THREAD
- Items: <count>
- Delta-Saved: true | false
- Anchor-Scalars:
  - <verbatim verified figures, dates, hashes, item/stat lines>
- Unverified-Gaps:
  - <cropped, occluded, or absent fields marked UNVERIFIED -- never guessed>
```

Every `05_Vault_Inbox/` delta file (`DELTA_<DOMAIN>_<YYYY-MM-DD>_<slug>.md`, plain `.md` only, `0` `.gdoc` stubs) starts with a 4-line key-value header: `delta_id`, `target_ptr`, `action` (`create_vault`, `append_card`, or `patch_section`), and `tier_c_policy`.
