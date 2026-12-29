"""Pure-stdlib negative-fixture regression tests for scripts/lint_skills.py.

Synthetic bad inputs are assembled dynamically so this test module itself remains
100% clean under lint_skills.py with zero scanner exemptions.
"""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import lint_skills  # noqa: E402


class TestLintSkillsNegativeFixtures(unittest.TestCase):
    """Verify lint_skills catches real hygiene, PII, secret, and routing regressions."""

    def test_live_repository_passes_cleanly(self) -> None:
        errors = lint_skills.lint_skills(REPO_ROOT, check_cartridge=True)
        self.assertEqual(errors, [], f"Live repo should have 0 lint errors, got: {errors}")

    def test_rejects_bom_non_ascii_and_control_bytes(self) -> None:
        bom_errs = lint_skills.scan_text_bytes(b"\xef\xbb\xbfhello\n", "synthetic/bom.md")
        self.assertTrue(any("UTF-8 BOM" in e for e in bom_errs), bom_errs)

        non_ascii_errs = lint_skills.scan_text_bytes(b"ok \xe2\x80\x94 dash\n", "synthetic/u.md")
        self.assertTrue(any("non-ASCII" in e for e in non_ascii_errs), non_ascii_errs)

        ctrl_errs = lint_skills.scan_text_bytes(b"line1\x07bell\n", "synthetic/ctrl.md")
        self.assertTrue(any("control byte" in e for e in ctrl_errs), ctrl_errs)

    def test_rejects_pii_secrets_paths_and_classifier_triggers(self) -> None:
        cases: list[tuple[str, str]] = [
            ("file_uri", "see " + "file:" + "///tmp/demo.md\n"),
            ("windows_drive_path", "path " + "D" + ":" + chr(92) + "Users" + chr(92) + "demo\n"),
            ("uk_mobile", "tel " + "07" + "123 456789\n"),
            ("uk_reg_plate", "car " + "YC" + "68 FGH\n"),
            ("uk_postcode", "addr " + "SW" + "1A 1AA\n"),
            ("uk_ni_number", "nino " + "AB" + " 12 34 56 C\n"),
            ("email_address", "mail " + "alice" + "@" + "example.org\n"),
            ("google_api_key", "key=" + "AI" + "za" + ("0" * 35) + "\n"),
            ("openai_or_anthropic_key", "tok=" + "sk" + "-proj-" + ("a" * 24) + "\n"),
            ("internal_archive_ref", "ref " + "L" + "12345 and " + "Screenshot_" + "2026_01.png\n"),
            ("dangling_bold_marker", "header\n" + "*" + "*" + "\ntrailer\n"),
            ("classifier_media_purged", "[" + "MEDIA_" + "PURGED]\n"),
            ("classifier_reset_contract", "[" + "RESET " + "CONTRACT]\n"),
            ("classifier_anti_summarizer", "[" + "Anti-" + "Summarizer Lock]\n"),
            ("classifier_violation_detected", "VIOLATION " + "DETECTED\n"),
            ("classifier_kill_shot", "Kill" + "-Shot\n"),
        ]
        for expected_rule, payload in cases:
            with self.subTest(rule=expected_rule):
                errs = lint_skills.scan_text_bytes(payload.encode("ascii"), "synthetic/bad.md")
                self.assertTrue(
                    any(f"matched forbidden rule '{expected_rule}'" in e and ":L" in e for e in errs),
                    f"Expected {expected_rule} with file:line, got {errs}",
                )

    def test_dvla_plate_regex_allows_hardware_tokens_like_ip67_cnc(self) -> None:
        clean_text = (
            "Hardware spec: IP67 CNC milled enclosure, IQ55 PCB test rig, "
            "ZR99 FPGA carrier board, fp16 moe, bf16 mlp, py39 env, ch02 the 12.5 W budget.\n"
        )
        errs = lint_skills.scan_text_bytes(clean_text.encode("ascii"), "synthetic/hw.md")
        self.assertEqual(errs, [], f"Hardware/lowercase tokens should not false-trigger: {errs}")

    def test_lowercase_postcode_ni_and_json_unicode_escape_detection(self) -> None:
        lower_pc = ("addr " + "sw" + "1a 1aa\n").encode("ascii")
        pc_errs = lint_skills.scan_text_bytes(lower_pc, "synthetic/lower_pc.md")
        self.assertTrue(any("uk_postcode" in e for e in pc_errs), pc_errs)

        lower_ni = ("nino " + "ab" + " 12 34 56 c\n").encode("ascii")
        ni_errs = lint_skills.scan_text_bytes(lower_ni, "synthetic/lower_ni.md")
        self.assertTrue(any("uk_ni_number" in e for e in ni_errs), ni_errs)

        # JSON \u0040 encodes '@' so raw text lacks '@' while decoded JSON exposes email_address
        escaped_json = ('{"contact": "alice' + r"\u0040" + 'example.org"}\n').encode("ascii")
        json_errs = lint_skills.scan_text_bytes(escaped_json, "synthetic/escaped.json")
        self.assertTrue(any("json_decoded" in e and "email_address" in e for e in json_errs), json_errs)

    def test_conditional_local_user_parameters_path_guards(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # No-op when absent (CI default)
            self.assertEqual(lint_skills.check_local_user_parameters(root), [])
            # Flags BRIDGE_ROOT == COLD_BACKUP_DIR and cloud-synced EXPORT_DIR
            (root / "user_parameters.md").write_text(
                "BRIDGE_ROOT: /tmp/same_dir\n"
                "COLD_BACKUP_DIR: /tmp/same_dir\n"
                "EXPORT_DIR: /Users/demo/OneDrive/exports\n",
                encoding="utf-8",
            )
            errs = lint_skills.check_local_user_parameters(root)
            joined = "\n".join(errs)
            self.assertIn("BRIDGE_ROOT must differ from COLD_BACKUP_DIR", joined)
            self.assertIn("EXPORT_DIR points inside a cloud-synced directory", joined)

    def test_rejects_broken_routing_fences_missing_gitignore_tmp_and_cartridge_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            mirror = Path(tmp) / "repo"
            shutil.copytree(
                REPO_ROOT,
                mirror,
                ignore=shutil.ignore_patterns(".git", "__pycache__", ".venv"),
            )

            # 1. Break .gitignore user_parameters.md guard
            (mirror / ".gitignore").write_text("__pycache__/\n", encoding="utf-8")
            # 2. Break audit-x routing fence (omit vault-ops and claim /mask-media)
            audit_p = mirror / "skills" / "audit-x" / "SKILL.md"
            audit_p.write_text(
                "---\nname: audit-x\ndescription: Auditor claiming /mask-media.\n---\n# Audit\n",
                encoding="utf-8",
            )
            # 3. Drop a stray .tmp artifact
            (mirror / "stray.tmp").write_text("junk\n", encoding="utf-8")
            # 4. Introduce cartridge drift
            (mirror / "MASTER_SKILLS_CARTRIDGE.md").write_text("stale\n", encoding="utf-8")

            errs = lint_skills.lint_skills(mirror, check_cartridge=True)
            joined = "\n".join(errs)
            self.assertIn(".gitignore must exclude user_parameters.md", joined)
            self.assertIn("audit-x description must explicitly fence off 'vault-ops'", joined)
            self.assertIn("audit-x description must not claim '/mask-media'", joined)
            self.assertIn("Stray temporary file detected: stray.tmp", joined)
            self.assertIn("MASTER_SKILLS_CARTRIDGE.md is out of sync", joined)


if __name__ == "__main__":
    unittest.main()
