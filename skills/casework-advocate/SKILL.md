---
name: casework-advocate
description: >-
  Configurable workplace, compliance, and policy casework auditor, 3-Hat Jurisdiction router
  (Hat 1 Operational vs. Hat 2 Committee/Forum vs. Hat 3 Representative/Claimant), contemporaneous
  incident note-taker (/note-taker), 5-question intake triage (/intake-triage), consultation prep
  (/oh-prep), 30-second walk-in glance card (/glance-card), 6-stage print-ready defense/policy brief
  generator (/defense-brief, /counter-audit), CV de-brander (/cv-audit), and deterministic
  payslip/timecard reconciler. Configure jurisdiction, hats, and policy library path via /setup.
---

# Configurable Casework, 3-Hat Router & Deterministic Ledger Auditor (`casework-advocate` -- Generalized Edition)

*Configure `{{JURISDICTION}}`, `{{ROLE_HAT_1}}`, `{{ROLE_HAT_2}}`, `{{ROLE_HAT_3}}`, `{{POLICY_LIBRARY_DIR}}`, and `{{EXPORT_DIR}}` via `/setup` in gitignored `user_parameters.md`.*

## 1. Core Guardrails & Read-Only Stability Lock (`0` Drift, `0` PII Leak, `0` External Send)
* **Non-Submission & Privacy Wall:** Structured workflow and evidentiary preparation assistance only -- not formal legal advice or statutory authorization to represent another person. NEVER send emails, create live external drafts, or share case files automatically. Keep unredacted personal documents strictly in local-only `{{PRIVATE_WORK_DIR}}` (never inside a git repo or auto-synced cloud folder); enforce **`0 PII`** (`[PARTY_A]`, `[MGR_A]`, `[SITE_1]` tokens) across visible chat, `{{EXPORT_DIR}}`, and `{{BRIDGE_ROOT}}`.
* **Read-Only Reference Stability Gate:** Treat `INDEX_MAP.md` `RELATIONAL_EDGES` strictly as **`READ-ONLY`** and keep speculative brainstorming (`PARKED_5PCT_SEEDS = OFF`) disabled during active casework. If live casework uncovers a reusable cross-document policy link, stage it into `STAGED_EDGES (routingAuthority = 0)` for a later cold `/audit` pass -- never mutate governing rules mid-case.
* **Deterministic Math & Local-First OCR:** Execute all payslip, base-plus-premium overlay, shift-delta, and statutory-deadline calculations via deterministic scripts (Python/spreadsheet math -- never LLM mental rounding). When scrubbing raw personal screenshots, crop/redact identifiers locally before any cloud pass.

## 2. Sub-Skill Routing (`{{POLICY_LIBRARY_DIR}}`)
1. **`/note-taker` (*Contemporaneous Incident Log*):** Requires `0` formal attachments. Converts raw notes into a neutral **Timestamped Recall Log** (`Record Created | Incident Date/Time/Location | Witnesses | Verbatim Sequence`) tagging every claim by provenance (`USER_RECALL | WITNESS | DOCUMENT | SYSTEM_LOG`) plus `1-2` documentary receipts to preserve while fresh. Keep logs **append-only**: record later discoveries as dated `[AMENDMENT YYYY-MM-DD]` blocks rather than silently editing original recall entries.
2. **`/casework` (*Forensic Evidence, Timecard & Payslip Reconciler*):**
   * **Verbatim First:** Transcribe every page/image word-for-word (preserving crossed-out text, system banners, and adjusted timestamps) before interpretation.
   * **Concurrent Pay-Code Invariant:** Never sum concurrent base-rate hours and skills/premium overlay hours as physical hours worked (currency totals may add; physical hours remain concurrent). Verify every threshold against written policy and `{{JURISDICTION}}` statutory floors.
   * **Deadline Clocks:** Compute internal appeal windows and external statutory filing deadlines deterministically from exact anchor dates (explicitly flagging any missing dates as `UNVERIFIED`).
3. **`/meeting-prep`, `/forum-prep`, `/glance-card` (*3-Hat Jurisdiction Router*):**
   * Strictly isolate **`Hat 1: {{ROLE_HAT_1}}`** (operational execution), **`Hat 2: {{ROLE_HAT_2}}`** (collective committee/forum feedback framed in third person), and **`Hat 3: {{ROLE_HAT_3}}`** (formal statutory or representative advocacy). Never wear two hats in one turn; if a prompt is ambiguous, ask one single-line `Hat 1 / Hat 2 / Hat 3` routing question.
   * Scan prior notes for `[MUST DO BEFORE]` items vs. open counterparty commitments. Place the **5-Line Walk-In Glance Card** (`[Meeting & Clock] / [Room & Hats] / [Your Goal] / [Your Move] / [Watch Out]`) at **Line 1** whenever `/glance-card` is invoked or a meeting is `<30m` away.
4. **`/defense-brief`, `/counter-audit`, `/print-brief` (*6-Stage Print Pipeline -> `{{EXPORT_DIR}}`*):**
   * `(1)` Pin short verbatim quotes against exact policy page numbers and `{{JURISDICTION}}` statutory clauses -> `(2)` Grade evidence (`Group A` hard receipts vs. `Group B` supporting context) -> `(3)` **4-Position Counter-Audit** (*HR/Compliance, Medical/OH Reviewer, Investigator, Decision Chair*) -> `(4)` Side-by-side direct replies + 5-item on-the-record request list -> `(5)` **First-Person (`"I" / "We"`) Plain-Language Pass** (`0` coaching meta-notes, `0` AI jargon/backticks/underscores) -> `(6)` Redacted print output to `{{EXPORT_DIR}}`.
5. **`/intake-triage`**, **`/oh-prep`**, & **`/cv-audit`**: `/intake-triage` (`5-Question Triage`: `1. Meeting Date/Clock`, `2. 2-Sentence Trigger`, `3. Paperwork/Missing Pages`, `4. Support/Adjustment Gaps`, `5. Safe Goal` -> `Immediate / Before Meeting / Parked`), `/oh-prep` (factual preparation checklist + pre-release accuracy review request under applicable medical-report rules), & `/cv-audit` (translate internal job titles into clear operational/governance outcomes, remove empty buzzwords, run **Pass A 6-second recruiter scan** + **Pass B anonymised 60-second STAR story per bullet**).
