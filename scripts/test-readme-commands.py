#!/usr/bin/env python3
"""Validate that the backend commands documented in README.md remain current.

The README's How-to-run and Testing sections tell newcomers to `cd apps/api`,
run `python -m pytest`, and `npm run verify` in apps/mobile. When a path or a
package script is renamed, those commands silently rot. This walks the fenced
bash blocks in README.md and checks the file-system facts behind the commands
that reference this repository's layout.

Run: python3 scripts/test-readme-commands.py
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"

FENCE = re.compile(r"```(?:bash|sh|shell)\n(.*?)```", re.DOTALL)


def readme_blocks() -> list:
    return FENCE.findall(README.read_text(encoding="utf8"))


def commands_in(block: str) -> list:
    out = []
    for line in block.splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            out.append(line)
    return out


class ReadmeCommandsRemainCurrent(unittest.TestCase):
    def setUp(self):
        self.lines = [c for block in readme_blocks() for c in commands_in(block)]

    def test_readme_has_runnable_commands(self):
        # If extraction drifts, the checks below would silently pass.
        self.assertGreater(len(self.lines), 3)

    def test_documented_directories_exist(self):
        # Every `cd <path>` in the README points at a directory in this repo.
        for line in self.lines:
            m = re.match(r"cd (\S+)$", line)
            if not m:
                continue
            target = ROOT / m.group(1)
            self.assertTrue(target.is_dir(), f"README tells people to cd into {m.group(1)!r}, which does not exist")

    def test_backend_entrypoint_exists(self):
        # `uvicorn app.main:app` from apps/api needs app/main.py.
        self.assertTrue((ROOT / "apps/api/app/main.py").is_file(), "apps/api/app/main.py is gone; the README uvicorn command is stale")

    def test_backend_tests_exist(self):
        # `python -m pytest` in apps/api collects apps/api/tests.
        tests = ROOT / "apps/api/tests"
        self.assertTrue((tests / "test_api_contract.py").is_file(), "the documented backend contract test is gone")
        self.assertGreater(len(list(tests.glob("test_*.py"))), 1)

    def test_mobile_verify_script_exists(self):
        pkg = ROOT / "apps/mobile/package.json"
        self.assertTrue(pkg.is_file(), "apps/mobile/package.json is gone; the README verify command is stale")
        scripts = __import__("json").loads(pkg.read_text(encoding="utf8")).get("scripts", {})
        for name in ("verify", "typecheck"):
            self.assertIn(name, scripts, f"apps/mobile has no npm script {name!r}; the README verify command is stale")

    def test_requirements_file_exists(self):
        # `pip install -r requirements.txt` from apps/api.
        self.assertTrue((ROOT / "apps/api/requirements.txt").is_file(), "apps/api/requirements.txt is gone; the README install command is stale")


if __name__ == "__main__":
    unittest.main()
