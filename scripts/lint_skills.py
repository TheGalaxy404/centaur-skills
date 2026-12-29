"""Standalone 6-Point Pre-Flight & Rule #6 Skill Linter for centaur-skills.

Zero third-party dependencies. Verifies:
1. All 6 expected skill directories exist with valid YAML frontmatter (name + description).
2. Core 3 routing fences (skill-setup mentions 6-skill & vault-ops; audit-x fences vault-ops and omits
   /mask-media; vault-ops includes Compaction Ledger + all 3 2-hop reference schemas).
3. Pure 7-bit ASCII (0 non-ASCII bytes), 0 control bytes, 0 UTF-8 BOM, 0 stray .tmp files.
4. Zero raw OS drive letters, personal paths, PII/secret/archive regexes, dangling bold markers, or
   upload classifier trigger phrases (reported with exact file:line locations).
5. MASTER_SKILLS_CARTRIDGE.md matches modular skills/*/SKILL.md sources byte-for-byte.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

EXPECTED_SIX_SKILLS: tuple[str, ...] = (
    "ag-bridge",
    "audit-x",
    "casework-advocate",
    "sandbox-brainstorm",
    "skill-setup",
    "vault-ops",
)
EXPECTED_VAULT_REFS: tuple[str, ...] = (
    "gaming_vaults.md",
    "asset_vehicle_vaults.md",
    "civil_ledger.md",
)
EXPECTED_TEMPLATES: tuple[str, ...] = (
    "INDEX_MAP.template.md",
    "MASTER_DIRECTORY_MAP.template.md",
    "SEED_VAULT_STARTER.md",
)

SKIP_DIRS = {".git", "__pycache__", ".venv"}
TEXT_EXTS = {".md", ".py", ".yml", ".yaml", ".txt", ".json"}

_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---", re.S)
_CTRL_BYTES_RE = re.compile(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]")

FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("file_uri", re.compile("file:" + "///", re.I)),
    ("windows_drive_path", re.compile(r"(?<![A-Za-z0-9_])[A-Za-z]:\\")),
    ("uk_mobile", re.compile(r"\b07\d{3}\s?\d{6}\b")),
    ("uk_reg_plate", re.compile(r"\b[A-HJ-PR-Y]{2}\d{2}\s?[A-HJ-PR-Z]{3}\b")),
    ("uk_postcode", re.compile(r"\b(?:[A-Z]{1,2}\d[A-Z\d]?\s?\d[ABD-HJLNP-UW-Z]{2})\b", re.I)),
    ("uk_ni_number", re.compile(r"\b[A-CEGHJ-PR-TW-Z]{2}\s?\d{2}\s?\d{2}\s?\d{2}\s?[A-D]\b", re.I)),
    ("email_address", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("google_api_key", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    ("openai_or_anthropic_key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}\b")),
    ("internal_archive_ref", re.compile(r"\bL\d{4,6}\b|Screenshot_2026|\.dotx\b|\.docx\b", re.I)),
    ("dangling_bold_marker", re.compile(r"^\*\*$", re.M)),
    ("classifier_media_purged", re.compile(r"\[MEDIA_PURGED\]", re.I)),
    ("classifier_reset_contract", re.compile(r"\[RESET CONTRACT\]", re.I)),
    ("classifier_anti_summarizer", re.compile(r"\[Anti-Summarizer Lock\]", re.I)),
    ("classifier_violation_detected", re.compile(r"VIOLATION DETECTED")),
    ("classifier_kill_shot", re.compile(r"Kill-Shot", re.I)),
)


def parse_frontmatter(path: Path) -> tuple[str, str]:
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    m = _FRONTMATTER_RE.match(raw)
    if not m:
        raise ValueError(f"{path}: missing YAML frontmatter")
    fm = m.group(1)
    name = ""
    desc_lines: list[str] = []
    in_desc = False
    for line in fm.splitlines():
        if line.startswith("name:"):
            in_desc = False
            name = line.split(":", 1)[1].strip().strip('"').strip("'")
        elif line.startswith("description:"):
            in_desc = True
            rest = line.split(":", 1)[1].strip()
            if rest and rest not in (">-", "|", ">", "|-"):
                desc_lines.append(rest)
        elif in_desc:
            if line.startswith(" ") or line.startswith("\t"):
                desc_lines.append(line.strip())
            else:
                in_desc = False
    desc = " ".join(desc_lines).strip()
    if not name or not desc:
        raise ValueError(f"{path}: incomplete YAML frontmatter (name={name!r})")
    return name, desc


def _iter_json_strings(obj: object):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(k, str):
                yield k
            yield from _iter_json_strings(v)
    elif isinstance(obj, list):
        for item in obj:
            yield from _iter_json_strings(item)


def scan_text_bytes(raw: bytes, rel_posix: str, skip_patterns: bool = False) -> list[str]:
    """Scan a single file's raw bytes for BOM, non-ASCII, control bytes, and forbidden patterns."""
    errors: list[str] = []
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{rel_posix}: contains UTF-8 BOM")
    bad_bytes = [idx for idx, b in enumerate(raw) if b > 127]
    if bad_bytes:
        errors.append(
            f"{rel_posix}: contains {len(bad_bytes)} non-ASCII byte(s), first at offset {bad_bytes[0]}"
        )
    ctrl_match = _CTRL_BYTES_RE.search(raw)
    if ctrl_match:
        errors.append(f"{rel_posix}: contains ASCII control byte at offset {ctrl_match.start()}")

    if skip_patterns:
        return errors

    text = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
    matched_rules: set[str] = set()
    for label, pat in FORBIDDEN_PATTERNS:
        for m in pat.finditer(text):
            line_no = text.count("\n", 0, m.start()) + 1
            errors.append(f"{rel_posix}:L{line_no} matched forbidden rule '{label}'")
            matched_rules.add(label)

    # Also decode JSON string values so \uXXXX escapes cannot bypass raw-text scanning
    if rel_posix.lower().endswith(".json"):
        try:
            parsed = json.loads(text)
        except Exception:
            parsed = None
        if parsed is not None:
            for val in _iter_json_strings(parsed):
                for label, pat in FORBIDDEN_PATTERNS:
                    if label not in matched_rules and pat.search(val):
                        errors.append(f"{rel_posix}:json_decoded matched forbidden rule '{label}'")
                        matched_rules.add(label)
    return errors


_SYNC_DIR_HINT_RE = re.compile(r"(?:onedrive|google\s*drive|dropbox|icloud)", re.I)


def check_local_user_parameters(root: Path) -> list[str]:
    """Optional local-only guard when gitignored user_parameters.md exists on disk (no-op in CI)."""
    params_path = root / "user_parameters.md"
    if not params_path.is_file():
        return []
    values: dict[str, str] = {}
    for line in params_path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"^\s*[-*]?\s*`?([A-Z0-9_]+)`?\s*[:=]\s*`?([^`]+?)`?\s*$", line)
        if m:
            k, v = m.group(1).strip(), m.group(2).strip()
            if v and "{{" not in v and "}}" not in v:
                values[k] = v
    errs: list[str] = []
    bridge = values.get("BRIDGE_ROOT", "")
    cold = values.get("COLD_BACKUP_DIR", "")
    if bridge and cold and Path(bridge).resolve() == Path(cold).resolve():
        errs.append("user_parameters.md: BRIDGE_ROOT must differ from COLD_BACKUP_DIR")
    for key in ("EXPORT_DIR", "PRIVATE_WORK_DIR"):
        val = values.get(key, "")
        if val and _SYNC_DIR_HINT_RE.search(val):
            errs.append(f"user_parameters.md: {key} points inside a cloud-synced directory")
    return errs


def lint_skills(root_dir: Path | None = None, check_cartridge: bool = True) -> list[str]:
    root = Path(root_dir) if root_dir is not None else ROOT_DIR
    skills_dir = root / "skills"
    errors: list[str] = []

    # 1. Check .gitignore excludes user_parameters.md
    gi = root / ".gitignore"
    if not gi.is_file() or "user_parameters.md" not in gi.read_text(encoding="utf-8"):
        errors.append(".gitignore must exclude user_parameters.md")

    # 2. Check all 6 skills & Core 3 routing invariants
    headers: dict[str, str] = {}
    for skill in EXPECTED_SIX_SKILLS:
        sp = skills_dir / skill / "SKILL.md"
        if not sp.is_file():
            errors.append(f"Missing required skill file: skills/{skill}/SKILL.md")
            continue
        try:
            name, desc = parse_frontmatter(sp)
        except ValueError as exc:
            errors.append(str(exc))
            continue
        if name != skill:
            errors.append(f"skills/{skill}/SKILL.md frontmatter name {name!r} != folder {skill!r}")
        headers[skill] = desc

    if "skill-setup" in headers:
        if "6-skill" not in headers["skill-setup"] or "vault-ops" not in headers["skill-setup"]:
            errors.append("skill-setup description must mention '6-skill' and 'vault-ops'")
    if "audit-x" in headers:
        if "vault-ops" not in headers["audit-x"]:
            errors.append("audit-x description must explicitly fence off 'vault-ops'")
        if "/mask-media" in headers["audit-x"]:
            errors.append("audit-x description must not claim '/mask-media' (owned by vault-ops)")

    vault_md = skills_dir / "vault-ops" / "SKILL.md"
    if vault_md.is_file():
        vbody = vault_md.read_text(encoding="utf-8")
        if "Compaction Ledger" not in vbody:
            errors.append("vault-ops/SKILL.md must define 'Compaction Ledger'")
        for ref in EXPECTED_VAULT_REFS:
            rp = skills_dir / "vault-ops" / "references" / ref
            if not rp.is_file():
                errors.append(f"Missing vault-ops reference schema: skills/vault-ops/references/{ref}")
            if f"references/{ref}" not in vbody:
                errors.append(f"vault-ops/SKILL.md must reference 'references/{ref}'")

    # 2b. Check all 3 intermediate-layer templates exist under templates/
    tpl_dir = root / "templates"
    for tpl in EXPECTED_TEMPLATES:
        if not (tpl_dir / tpl).is_file():
            errors.append(f"Missing intermediate-layer template: templates/{tpl}")

    # 3. Scan every tracked text file for 7-bit ASCII, 0 BOM, 0 ctrl bytes, 0 .tmp, 0 forbidden hits
    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        rel_posix = rel.as_posix()
        if path.suffix.lower() == ".tmp":
            errors.append(f"Stray temporary file detected: {rel_posix}")
            continue
        if path.name == "user_parameters.md":
            continue
        if path.suffix.lower() not in TEXT_EXTS and path.name not in (".gitignore", "LICENSE"):
            continue

        raw = path.read_bytes()
        errors.extend(
            scan_text_bytes(raw, rel_posix, skip_patterns=(rel_posix == "scripts/lint_skills.py"))
        )

    # 3b. Optional local-only check when gitignored user_parameters.md exists on disk
    errors.extend(check_local_user_parameters(root))

    # 4. Verify compiled MASTER_SKILLS_CARTRIDGE.md is synced with skills/*/SKILL.md
    if check_cartridge:
        scripts_path = str(ROOT_DIR / "scripts")
        if scripts_path not in sys.path:
            sys.path.insert(0, scripts_path)
        import build_cartridge

        orig_root = build_cartridge.ROOT_DIR
        orig_skills = build_cartridge.SKILLS_DIR
        orig_params = build_cartridge.PARAMS_TEMPLATE
        try:
            build_cartridge.ROOT_DIR = root
            build_cartridge.SKILLS_DIR = skills_dir
            build_cartridge.PARAMS_TEMPLATE = root / "user_parameters.template.md"
            expected_cartridge = build_cartridge.render_cartridge()
        finally:
            build_cartridge.ROOT_DIR = orig_root
            build_cartridge.SKILLS_DIR = orig_skills
            build_cartridge.PARAMS_TEMPLATE = orig_params

        cart_path = root / "MASTER_SKILLS_CARTRIDGE.md"
        if not cart_path.is_file():
            errors.append("Missing MASTER_SKILLS_CARTRIDGE.md (run python -B scripts/build_cartridge.py)")
        else:
            actual_cartridge = cart_path.read_text(encoding="utf-8").replace("\r\n", "\n")
            if actual_cartridge != expected_cartridge:
                errors.append("MASTER_SKILLS_CARTRIDGE.md is out of sync with skills/*/SKILL.md")

    return errors


def main() -> int:
    errs = lint_skills()
    if errs:
        print("SKILL LINT FAILED:")
        for e in errs:
            print(f" - {e}")
        return 1
    print(
        "SKILL LINT PASSED: 6/6 skills valid, 3/3 vault-ops refs present, 3/3 intermediate templates present, "
        "cartridge synced, 0 PII/drive/non-ASCII hits."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
