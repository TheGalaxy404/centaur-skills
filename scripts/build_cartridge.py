"""Compile modular skills/*/SKILL.md files into a single paste-ready MASTER_SKILLS_CARTRIDGE.md.

Zero third-party dependencies. Run with --check in CI to verify the compiled cartridge stays
byte-identical to the modular skill sources.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT_DIR / "skills"
OUT_PATH = ROOT_DIR / "MASTER_SKILLS_CARTRIDGE.md"
PARAMS_TEMPLATE = ROOT_DIR / "user_parameters.template.md"

SKILL_ORDER: tuple[str, ...] = (
    "skill-setup",
    "ag-bridge",
    "audit-x",
    "casework-advocate",
    "sandbox-brainstorm",
    "vault-ops",
)

_FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?", re.S)


def _strip_frontmatter(text: str) -> tuple[str, str]:
    m = _FRONTMATTER_RE.match(text)
    if not m:
        return "", text.strip()
    fm = m.group(1)
    desc_lines: list[str] = []
    in_desc = False
    for line in fm.splitlines():
        if line.startswith("description:"):
            in_desc = True
            rest = line.split(":", 1)[1].strip()
            if rest and rest not in (">-", "|", ">", "|-"):
                desc_lines.append(rest)
            continue
        if in_desc:
            if line.startswith(" ") or line.startswith("\t"):
                desc_lines.append(line.strip())
            else:
                in_desc = False
    desc = " ".join(desc_lines).strip()
    body = text[m.end() :].strip()
    return desc, body


def render_cartridge() -> str:
    parts: list[str] = [
        "# Centaur 6-Skill Master Cartridge (`MASTER_SKILLS_CARTRIDGE.md`)",
        "",
        "Single-file, pure-ASCII Markdown edition of the generalized 6-skill Centaur suite designed for",
        "Gemini Gems, mobile/web AI chats, or single-prompt system instructions. Generated deterministically",
        "from `skills/*/SKILL.md` by `scripts/build_cartridge.py`.",
        "",
        "## Quickstart",
        "1. Paste this file into your Gemini Gem / custom assistant instructions (or upload it as a knowledge doc).",
        "2. Type `/setup` on Turn 1 to configure your own local paths, hardware limits, and role hats.",
        "3. Paste your filled `user_parameters.md` block at the start of future chats or keep it attached privately.",
        "",
        "## Skill Routing Index (6 Skills)",
    ]

    bodies: list[tuple[str, str]] = []
    for idx, skill in enumerate(SKILL_ORDER, start=1):
        skill_path = SKILLS_DIR / skill / "SKILL.md"
        raw = skill_path.read_text(encoding="utf-8").replace("\r\n", "\n")
        desc, body = _strip_frontmatter(raw)
        parts.append(f"{idx}. **`{skill}`:** {desc}")
        bodies.append((skill, body))

    parts.append("")
    parts.append("---")
    parts.append("")
    for idx, (skill, body) in enumerate(bodies, start=1):
        parts.append(f"## Module {idx}: `{skill}`")
        parts.append("")
        parts.append(body)
        parts.append("")
        parts.append("---")
        parts.append("")

    parts.append("## Parameter Template (`user_parameters.template.md`)")
    parts.append("")
    parts.append(PARAMS_TEMPLATE.read_text(encoding="utf-8").replace("\r\n", "\n").strip())
    parts.append("")
    return "\n".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check MASTER_SKILLS_CARTRIDGE.md.")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if MASTER_SKILLS_CARTRIDGE.md is out of date.")
    args = parser.parse_args()

    rendered = render_cartridge()
    if args.check:
        if not OUT_PATH.is_file():
            print("FAIL: MASTER_SKILLS_CARTRIDGE.md does not exist. Run scripts/build_cartridge.py.")
            return 1
        current = OUT_PATH.read_text(encoding="utf-8").replace("\r\n", "\n")
        if current != rendered:
            print("FAIL: MASTER_SKILLS_CARTRIDGE.md is out of date. Run python -B scripts/build_cartridge.py.")
            return 1
        print(f"CARTRIDGE CHECK PASSED: {len(rendered)} bytes, pure ASCII={rendered.isascii()}")
        return 0

    OUT_PATH.write_bytes(rendered.encode("utf-8"))
    print(f"Built {OUT_PATH.name} ({len(rendered)} bytes, pure ASCII={rendered.isascii()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
