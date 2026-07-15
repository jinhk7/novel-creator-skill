#!/usr/bin/env python3
"""Codex entry-skill and portable-installer regression tests."""

import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from typing import Dict, Optional


REPO_ROOT = Path(__file__).resolve().parents[2]
INSTALLER = REPO_ROOT / "scripts" / "install-portable-skill.sh"
ENTRY_ROOT = REPO_ROOT / "codex-entry-skills"
README = REPO_ROOT / "README.md"
CODEX_MAP = REPO_ROOT / "references" / "codex-command-map.md"
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def simple_yaml_value(path: Path, key: str) -> str:
    pattern = re.compile(rf"^\s*{re.escape(key)}:\s*(.+?)\s*$", re.MULTILINE)
    match = pattern.search(path.read_text(encoding="utf-8"))
    if not match:
        raise AssertionError(f"{path}: missing {key}")
    return match.group(1).strip().strip('"').strip("'")


def command_map_from_section(path: Path, heading: Optional[str] = None) -> Dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if heading:
        start = text.index(heading)
        text = text[start:]
        separator = text.find("\n---")
        if separator >= 0:
            text = text[:separator]

    result: Dict[str, str] = {}
    row = re.compile(
        r"^\|\s*`(?P<command>/[^`]+)`\s*\|\s*`\$(?P<skill>[a-z0-9-]+)`\s*\|"
    )
    for line in text.splitlines():
        match = row.match(line)
        if not match:
            continue
        command = match.group("command")
        if command in result:
            raise AssertionError(f"{path}: duplicate command row {command}")
        result[command] = match.group("skill")
    return result


def source_entries() -> Dict[str, Path]:
    return {
        path.name: path
        for path in sorted(ENTRY_ROOT.iterdir())
        if path.is_dir() and (path / "SKILL.md").exists()
    }


class TestCodexEntryContract(unittest.TestCase):
    def test_readme_commands_have_one_to_one_entry_skills(self):
        entries = source_entries()
        readme_map = command_map_from_section(README, "## 完整命令参考")
        installed_map = command_map_from_section(CODEX_MAP)

        self.assertEqual(len(readme_map), 30)
        self.assertEqual(readme_map, installed_map)
        self.assertEqual(set(readme_map.values()), set(entries))
        self.assertEqual(len(set(readme_map.values())), len(readme_map))

    def test_entry_skill_metadata_is_valid_and_unique(self):
        entries = source_entries()
        skill_names = []
        display_names = []

        for folder_name, entry_dir in entries.items():
            skill_file = entry_dir / "SKILL.md"
            agent_file = entry_dir / "agents" / "openai.yaml"
            self.assertTrue(agent_file.exists(), agent_file)

            skill_name = simple_yaml_value(skill_file, "name")
            description = simple_yaml_value(skill_file, "description")
            display_name = simple_yaml_value(agent_file, "display_name")
            short_description = simple_yaml_value(agent_file, "short_description")
            default_prompt = simple_yaml_value(agent_file, "default_prompt")
            body = skill_file.read_text(encoding="utf-8")

            self.assertEqual(skill_name, folder_name)
            self.assertRegex(skill_name, SKILL_NAME_RE)
            self.assertNotIn("TODO", description)
            self.assertGreaterEqual(len(short_description), 25)
            self.assertLessEqual(len(short_description), 64)
            self.assertIn(f"${folder_name}", default_prompt)
            self.assertIn("../novel-claude-ai/SKILL.md", body)
            self.assertIn(f"/{display_name}", body)
            self.assertIn(f"${folder_name}", body)
            self.assertNotIn("`references/", body)
            for relative_script in re.findall(
                r"<SKILL_ROOT>/(scripts/[a-zA-Z0-9_.-]+)", body
            ):
                self.assertTrue(
                    (REPO_ROOT / relative_script).exists(),
                    f"{skill_file}: missing {relative_script}",
                )
            for reference_name in re.findall(
                r"`\.\./novel-claude-ai/references/([^`]+)`", body
            ):
                self.assertTrue(
                    (REPO_ROOT / "references" / reference_name).exists(),
                    f"{skill_file}: missing references/{reference_name}",
                )

            skill_names.append(skill_name)
            display_names.append(display_name)

        root_display = simple_yaml_value(REPO_ROOT / "agents" / "openai.yaml", "display_name")
        self.assertEqual(len(skill_names), len(set(skill_names)))
        self.assertEqual(len(display_names), len(set(display_names)))
        self.assertNotIn(root_display, display_names)

    def test_continue_and_resume_intents_are_disambiguated(self):
        continue_description = simple_yaml_value(
            ENTRY_ROOT / "novel-continue" / "SKILL.md", "description"
        )
        resume_description = simple_yaml_value(
            ENTRY_ROOT / "novel-resume" / "SKILL.md", "description"
        )
        self.assertIn("日常推进", continue_description)
        self.assertIn("恢复中断", resume_description)


class TestCodexInstall(unittest.TestCase):
    def setUp(self):
        self.tmpdir = Path(tempfile.mkdtemp(prefix="novel_codex_install_"))
        self.skills_root = self.tmpdir / ".codex" / "skills"
        self.main_dest = self.skills_root / "novel-claude-ai"
        self.entries = source_entries()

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

    def test_installs_main_and_all_distinct_entry_skills(self):
        proc = self.install()
        self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)

        installed_dirs = {path.name for path in self.skills_root.iterdir() if path.is_dir()}
        self.assertEqual(installed_dirs, {"novel-claude-ai", *self.entries.keys()})

        for folder_name, source_dir in self.entries.items():
            installed_dir = self.skills_root / folder_name
            installed_body = (installed_dir / "SKILL.md").read_text(encoding="utf-8")
            self.assertEqual(
                simple_yaml_value(installed_dir / "SKILL.md", "name"),
                folder_name,
            )
            self.assertEqual(
                (installed_dir / "agents" / "openai.yaml").read_text(encoding="utf-8"),
                (source_dir / "agents" / "openai.yaml").read_text(encoding="utf-8"),
            )
            self.assertTrue(
                (installed_dir.parent / "novel-claude-ai" / "SKILL.md").exists()
            )
            for relative_path in re.findall(
                r"`(\.\./novel-claude-ai/(?:SKILL\.md|references/[^`]+))`",
                installed_body,
            ):
                self.assertTrue(
                    (installed_dir / relative_path).resolve().exists(),
                    f"{installed_dir}: unresolved sibling path {relative_path}",
                )

        self.assertTrue((self.main_dest / "agents" / "openai.yaml").exists())
        self.assertTrue((self.main_dest / "references" / "codex-command-map.md").exists())
        manifest = json.loads((self.main_dest / "TOOL_COMPAT.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["codex_entry_skills"], sorted(self.entries))
        self.assertEqual(
            manifest["chapter_release_pipeline"],
            [
                "$novel-update-memory",
                "$novel-check-consistency",
                "$novel-calibrate-style",
                "$novel-copyedit",
                "$novel-gate-check",
            ],
        )
        self.assertEqual(
            manifest["recommended_beginner_flow"][:3],
            ["$novel-beginner-mode 开启", "$novel-start", "$novel-continue"],
        )

    def test_force_replaces_stale_entry_contents(self):
        first = self.install()
        self.assertEqual(first.returncode, 0, first.stderr or first.stdout)

        stale_skill = self.skills_root / "novel-start" / "SKILL.md"
        stale_skill.write_text("stale duplicate entry\n", encoding="utf-8")
        second = self.install()
        self.assertEqual(second.returncode, 0, second.stderr or second.stdout)
        self.assertIn("name: novel-start", stale_skill.read_text(encoding="utf-8"))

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
