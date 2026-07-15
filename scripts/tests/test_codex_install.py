#!/usr/bin/env python3
"""Codex portable installer regression tests."""

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
INSTALLER = REPO_ROOT / "scripts" / "install-portable-skill.sh"


class TestCodexInstall(unittest.TestCase):
    def setUp(self):
        self.tmpdir = Path(tempfile.mkdtemp(prefix="novel_codex_install_"))
        self.skills_root = self.tmpdir / ".codex" / "skills"
        self.main_dest = self.skills_root / "novel-claude-ai"

    def tearDown(self):
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def install(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                "bash",
                str(INSTALLER),
                "--tool",
                "codex",
                "--dest",
                str(self.main_dest),
                "--force",
            ],
            capture_output=True,
            text=True,
        )

    def test_installs_main_and_distinct_entry_skills(self):
        proc = self.install()
        self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)

        expected = {
            "novel-claude-ai": "novel-claude-ai",
            "novel-start": "novel-start",
            "novel-continue": "novel-continue",
            "novel-repair": "novel-repair",
        }
        for folder, skill_name in expected.items():
            skill_file = self.skills_root / folder / "SKILL.md"
            self.assertTrue(skill_file.exists(), skill_file)
            self.assertIn(f"name: {skill_name}", skill_file.read_text(encoding="utf-8"))

        self.assertTrue((self.main_dest / "agents" / "openai.yaml").exists())
        manifest = json.loads((self.main_dest / "TOOL_COMPAT.json").read_text(encoding="utf-8"))
        self.assertEqual(
            manifest["codex_entry_skills"],
            ["novel-start", "novel-continue", "novel-repair"],
        )
        self.assertEqual(manifest["recommended_beginner_flow"][0], "$novel-start")

    def test_refuses_to_overwrite_installed_source_directory(self):
        first = self.install()
        self.assertEqual(first.returncode, 0, first.stderr or first.stdout)

        installed_script = self.main_dest / "scripts" / "install-portable-skill.sh"
        second = subprocess.run(
            [
                "bash",
                str(installed_script),
                "--tool",
                "codex",
                "--dest",
                str(self.main_dest),
                "--force",
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(second.returncode, 6, second.stderr or second.stdout)
        self.assertTrue((self.main_dest / "SKILL.md").exists())


if __name__ == "__main__":
    unittest.main()
