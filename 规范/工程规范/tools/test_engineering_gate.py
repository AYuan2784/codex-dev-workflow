"""Tests for the bundled runner, not for any adopting application's behavior."""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

RUNNER = Path(__file__).with_name("engineering_gate.py").resolve()


class GateTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def check(self, name: str = "unit", code: str = "pass") -> dict:
        return {"id": name, "kind": "run", "command": [sys.executable, "-c", code],
                "cwd": ".", "timeout_seconds": 5}

    def invoke(self, checks: list | None, *, budget: int = 15, validate: bool = False) -> subprocess.CompletedProcess:
        if checks is not None:
            payload = {"schema_version": 1, "max_seconds": budget, "checks": checks}
            (self.root / "quality-gates.json").write_text(json.dumps(payload), encoding="utf-8")
        cmd = [sys.executable, str(RUNNER), "--root", str(self.root)]
        if validate:
            cmd.append("--validate-only")
        return subprocess.run(cmd, text=True, capture_output=True, timeout=20)

    def waiver(self, expiry: str) -> dict:
        (self.root / "approval.md").write_text("Test-only approval fixture", encoding="utf-8")
        return {"id": "typecheck", "kind": "waived", "reason": "Test fixture only",
                "owner": "test-owner", "expires": expiry, "approval": "approval.md"}

    def test_missing_config_fails_closed(self) -> None:
        result = self.invoke(None)
        self.assertEqual(result.returncode, 2)
        self.assertIn("CONFIG_INVALID", result.stderr)

    def test_empty_command_does_not_pass(self) -> None:
        entry = self.check(); entry["command"] = []
        self.assertEqual(self.invoke([entry]).returncode, 2)

    def test_validate_only_does_not_run_code(self) -> None:
        result = self.invoke([self.check(code="from pathlib import Path; Path('executed').touch()")], validate=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn("CONFIG_OK_NOT_EXECUTED", result.stdout)
        self.assertFalse((self.root / "executed").exists())

    def test_success_is_reported(self) -> None:
        result = self.invoke([self.check()])
        self.assertEqual(result.returncode, 0)
        self.assertIn("unit: PASS", result.stdout)
        self.assertIn("GATE_PASSED", result.stdout)

    def test_command_failure_propagates(self) -> None:
        result = self.invoke([self.check(code="raise SystemExit(7)")])
        self.assertEqual(result.returncode, 1)
        self.assertIn("exit 7", result.stdout)
        self.assertIn("GATE_FAILED", result.stdout)

    def test_timeout_fails(self) -> None:
        entry = self.check(code="import time; time.sleep(10)"); entry["timeout_seconds"] = 1
        result = self.invoke([entry])
        self.assertEqual(result.returncode, 1)
        self.assertIn("timeout", result.stdout)

    def test_total_budget_prevents_later_execution(self) -> None:
        result = self.invoke([
            self.check("slow", "import time; time.sleep(10)"),
            self.check("later", "from pathlib import Path; Path('executed').touch()"),
        ], budget=1)
        self.assertEqual(result.returncode, 1)
        self.assertIn("later: NOT_RUN", result.stdout)
        self.assertFalse((self.root / "executed").exists())

    def test_expired_waiver_is_rejected(self) -> None:
        yesterday = (dt.date.today() - dt.timedelta(days=1)).isoformat()
        self.assertEqual(self.invoke([self.check(), self.waiver(yesterday)]).returncode, 2)

    def test_valid_waiver_is_not_called_pass(self) -> None:
        tomorrow = (dt.date.today() + dt.timedelta(days=1)).isoformat()
        result = self.invoke([self.check(), self.waiver(tomorrow)])
        self.assertEqual(result.returncode, 0)
        self.assertIn("typecheck: WAIVED", result.stdout)
        self.assertNotIn("typecheck: PASS", result.stdout)
        self.assertIn("GATE_PASSED_WITH_WAIVERS", result.stdout)

    def test_all_waived_cannot_pass(self) -> None:
        tomorrow = (dt.date.today() + dt.timedelta(days=1)).isoformat()
        self.assertEqual(self.invoke([self.waiver(tomorrow)]).returncode, 2)

    def test_path_escape_is_rejected(self) -> None:
        entry = self.check(); entry["cwd"] = ".."
        self.assertEqual(self.invoke([entry]).returncode, 2)

    def test_duplicate_check_ids_are_rejected(self) -> None:
        self.assertEqual(self.invoke([self.check(), self.check()]).returncode, 2)

    def test_preflight_validates_all_before_execution(self) -> None:
        first = self.check("first", "from pathlib import Path; Path('executed').touch()")
        second = self.check("invalid"); second["command"] = []
        self.assertEqual(self.invoke([first, second]).returncode, 2)
        self.assertFalse((self.root / "executed").exists())

    def test_missing_binary_fails(self) -> None:
        entry = self.check(); entry["command"] = [str(self.root / "does-not-exist-987")]
        result = self.invoke([entry])
        self.assertEqual(result.returncode, 1)
        self.assertIn("launch error", result.stdout)

    def test_missing_approval_is_rejected(self) -> None:
        tomorrow = (dt.date.today() + dt.timedelta(days=1)).isoformat()
        entry = self.waiver(tomorrow); entry["approval"] = "absent.md"
        self.assertEqual(self.invoke([self.check(), entry]).returncode, 2)


if __name__ == "__main__":
    unittest.main()
