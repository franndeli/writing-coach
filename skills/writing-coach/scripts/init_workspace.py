#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "workspace"


def is_redundant_gitkeep(src: Path, dst: Path) -> bool:
    return src.name == ".gitkeep" and dst.parent.exists() and any(dst.parent.iterdir())


def init_workspace(target: Path, template: Path = TEMPLATE, git: bool = True) -> tuple[list[Path], list[Path]]:
    target = target.expanduser().resolve()
    if template.resolve() == target or template.resolve() in target.parents:
        raise ValueError("refusing to create a workspace inside the skill's own directory")
    added: list[Path] = []
    skipped: list[Path] = []
    for src in sorted(p for p in template.rglob("*") if p.is_file()):
        rel = src.relative_to(template)
        dst = target / rel
        if dst.exists():
            skipped.append(rel)
        elif not is_redundant_gitkeep(src, dst):
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            added.append(rel)
    if git and not (target / ".git").exists() and shutil.which("git"):
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=target, check=False)
    return added, skipped


def _utf8_stdout() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Create or complete a private writing-coach workspace. Never overwrites a file.")
    ap.add_argument("dir", nargs="?", default="~/writing", help="workspace folder (default ~/writing)")
    args = ap.parse_args(argv)
    _utf8_stdout()
    target = Path(args.dir).expanduser()
    try:
        added, skipped = init_workspace(target)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    print(f"Workspace: {target.resolve()}")
    print(f"  added {len(added)} file(s), kept {len(skipped)} existing file(s) untouched")
    for rel in added:
        print(f"  + {rel}")
    print("\nKeep this folder private. Next: add your published posts to samples/ and open your agent here.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
