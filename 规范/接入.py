"""Merge one portable workflow package. Preview by default."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument("--home", type=Path, default=Path(os.environ.get("CODEX_HOME", Path.home() / ".codex")))
parser.add_argument("--apply", action="store_true")
args = parser.parse_args()
src = Path(__file__).resolve().parent
home = args.home.resolve()
cfg = json.loads((src / "迁移清单.json").read_text("utf8"))
tag = cfg["id"]
folder = home / "workflow-rules" / tag
entries = []
updates = []
conflicts = []
for item in cfg["files"]:
    name = item["file"]
    source = src / name
    data = source.read_bytes()
    if hashlib.sha256(data).hexdigest() != item["sha256"]:
        raise SystemExit("文件校验失败 " + name)
    if name.startswith(("skills/", "references/")):
        target = home / name
    else:
        target = folder / name
    if not target.resolve().is_relative_to(home):
        raise SystemExit("目标超出所选目录")
    if target.exists():
        if target.read_bytes() != data:
            current_hash = hashlib.sha256(target.read_bytes()).hexdigest()
            known_releases = set(item.get("earlier_sha256", []))
            known_releases.add(item.get("previous_sha256"))
            if current_hash in known_releases:
                updates.append((target, data, current_hash))
            else:
                conflicts.append(str(target))
    else:
        entries.append((target, data))
if conflicts:
    raise SystemExit("已有不同内容，请比较并合并后重试\n" + "\n".join(conflicts))
global_rules = home / "AGENTS.md"
old = global_rules.read_bytes() if global_rules.exists() else b""
anchor = folder / "AGENTS.md"
line = (f"\n\n<!-- workflow-{tag} -->\n- {cfg['trigger']}时，先完整读取 <{anchor.as_posix()}>。域内 skills/ 和 references/ 相对于当前 Codex 用户目录，其余随包文档相对于该规则文件。\n").encode()
add_rule = f"<!-- workflow-{tag} -->".encode() not in old
print(f"{tag}: {len(entries)} new, {len(updates)} upgrades; global entry: {add_rule}; apply: {args.apply}")
if args.apply:
    for target, data in entries:
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as stream:
            stream.write(data)
    for target, data, prior in updates:
        if hashlib.sha256(target.read_bytes()).hexdigest() != prior:
            raise SystemExit("文件刚被修改，请重新比较 " + str(target))
        with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as stream:
            stream.write(data)
            temp_name = stream.name
        try:
            os.replace(temp_name, target)
        finally:
            Path(temp_name).unlink(missing_ok=True)
    if add_rule:
        home.mkdir(parents=True, exist_ok=True)
        if global_rules.exists() and global_rules.read_bytes() != old:
            raise SystemExit("全局约定刚被更新，请重新运行")
        with global_rules.open("ab") as stream:
            stream.write(line)
