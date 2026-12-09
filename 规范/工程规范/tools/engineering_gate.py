#!/usr/bin/env python3
"""Run reviewed project checks, fail closed on invalid configuration.

Python 3.11+, standard library only. Not a sandbox or a security scanner.
Commands inherit the user's environment and permissions. Never run untrusted
repository code with production credentials. See docs/engineering/quality-gates.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time
from typing import Any


class ConfigError(ValueError):
    """The complete check configuration is not ready for execution."""


def inside(root: Path, value: str) -> Path:
    if not isinstance(value, str) or not value.strip():
        raise ConfigError("paths must be non-empty strings")
    candidate = (root / value).resolve()
    if not candidate.is_relative_to(root):
        raise ConfigError("path is outside the selected repository")
    return candidate


def positive_int(value: Any, name: str) -> int:
    if type(value) is not int or value <= 0:
        raise ConfigError(f"{name} must be a positive integer")
    return value


def load_config(root: Path, filename: str) -> dict[str, Any]:
    path = inside(root, filename)
    try:
        config = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ConfigError(f"cannot read configuration: {type(exc).__name__}") from exc
    if not isinstance(config, dict) or type(config.get("schema_version")) is not int or config["schema_version"] != 1:
        raise ConfigError("schema_version must be 1")
    positive_int(config.get("max_seconds"), "max_seconds")
    checks = config.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ConfigError("checks must be a non-empty list")
    seen: set[str] = set()
    runnable = 0
    for check in checks:
        if not isinstance(check, dict):
            raise ConfigError("each check must be an object")
        name = check.get("id")
        if not isinstance(name, str) or not re.fullmatch(r"[a-z][a-z0-9_.-]{0,63}", name):
            raise ConfigError("check id must be 1-64 lowercase identifier characters")
        if name in seen:
            raise ConfigError(f"duplicate check id: {name}")
        seen.add(name)
        kind = check.get("kind", "run")
        if kind == "run":
            command = check.get("command")
            if not isinstance(command, list) or not command or any(
                not isinstance(arg, str) or "\x00" in arg for arg in command
            ) or (isinstance(command, list) and bool(command) and isinstance(command[0], str) and not command[0].strip()):
                raise ConfigError(f"{name}: command must be a valid argv list with a non-empty executable")
            positive_int(check.get("timeout_seconds"), f"{name}.timeout_seconds")
            cwd = inside(root, check.get("cwd", "."))
            if not cwd.is_dir():
                raise ConfigError(f"{name}: working directory does not exist")
            runnable += 1
        elif kind == "waived":
            for field in ("reason", "owner", "expires", "approval"):
                if not isinstance(check.get(field), str) or not check[field].strip():
                    raise ConfigError(f"{name}: waiver requires {field}")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", check["expires"]):
                raise ConfigError(f"{name}: expires must use YYYY-MM-DD")
            try:
                expires = dt.date.fromisoformat(check["expires"])
            except ValueError as exc:
                raise ConfigError(f"{name}: invalid expiry date") from exc
            if expires < dt.date.today():
                raise ConfigError(f"{name}: waiver expired")
            if not inside(root, check["approval"]).is_file():
                raise ConfigError(f"{name}: approval record does not exist")
        else:
            raise ConfigError(f"{name}: kind must be run or waived")
    if runnable == 0:
        raise ConfigError("at least one real check must run; all-waived is not success")
    return config


def stop_process_tree(process: subprocess.Popen[Any]) -> None:
    """Best-effort cleanup; isolated CI workers are still required for containment."""
    try:
        if os.name == "nt":
            subprocess.run(
                ["taskkill", "/PID", str(process.pid), "/T", "/F"],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                timeout=5, check=False,
            )
        else:
            os.killpg(process.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        if process.poll() is None:
            process.kill()
        process.wait(timeout=5)
    except (OSError, subprocess.SubprocessError):
        pass


def run_checks(root: Path, config: dict[str, Any]) -> int:
    deadline = time.monotonic() + config["max_seconds"]
    failed = False
    has_waivers = False
    for check in config["checks"]:
        name = check["id"]
        if check.get("kind", "run") == "waived":
            # Names and expiry only: avoid echoing approval text or secrets.
            print(f"{name}: WAIVED (expires {check['expires']}; see approved record)", flush=True)
            has_waivers = True
            continue
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            print(f"{name}: NOT_RUN (total time budget exhausted)", flush=True)
            failed = True
            continue
        print(f"{name}: RUNNING", flush=True)
        process: subprocess.Popen[Any] | None = None
        try:
            # argv is a reviewed fixed command, not an untrusted shell string.
            options: dict[str, Any] = {"cwd": inside(root, check.get("cwd", ".")), "shell": False}
            if os.name == "nt":
                options["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
            else:
                options["start_new_session"] = True
            process = subprocess.Popen(check["command"], **options)
            result = process.wait(timeout=min(check["timeout_seconds"], remaining))
            if result == 0:
                print(f"{name}: PASS", flush=True)
            else:
                print(f"{name}: FAIL (exit {result})", flush=True)
                failed = True
        except subprocess.TimeoutExpired:
            if process is not None:
                stop_process_tree(process)
            print(f"{name}: FAIL (timeout)", flush=True)
            failed = True
        except KeyboardInterrupt:
            if process is not None:
                stop_process_tree(process)
            print(f"{name}: INTERRUPTED", flush=True)
            return 130
        except (OSError, ValueError) as exc:
            if process is not None:
                stop_process_tree(process)
            print(f"{name}: FAIL (launch error: {type(exc).__name__})", flush=True)
            failed = True
    if failed:
        print("GATE_FAILED", flush=True)
        return 1
    print("GATE_PASSED_WITH_WAIVERS" if has_waivers else "GATE_PASSED", flush=True)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--config", default="quality-gates.json")
    parser.add_argument("--validate-only", action="store_true", help="Check config without executing commands")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if not root.is_dir():
        print("CONFIG_INVALID: root is not a directory", file=sys.stderr)
        return 2
    try:
        config = load_config(root, args.config)
    except (ConfigError, OSError, RuntimeError, ValueError) as exc:
        print(f"CONFIG_INVALID: {exc}", file=sys.stderr)
        return 2
    if args.validate_only:
        print("CONFIG_OK_NOT_EXECUTED")
        return 0
    return run_checks(root, config)


if __name__ == "__main__":
    raise SystemExit(main())
