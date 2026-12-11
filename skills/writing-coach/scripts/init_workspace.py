#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from inputs import InputError, utf8_stdout

SKILL_DIR = Path(__file__).resolve().parent.parent
TEMPLATE = SKILL_DIR / "assets" / "workspace"


def tool_root(skill_dir: Path) -> Path:
    checkout = skill_dir.parents[1]
    is_checkout = (checkout / ".claude-plugin" / "plugin.json").is_file() and checkout / "skills" / skill_dir.name == skill_dir
    return checkout if is_checkout else skill_dir


def refuse_inside_tool(target: Path, skill_dir: Path) -> None:
    root = tool_root(skill_dir.resolve())
    if target == root or root in target.parents:
        raise InputError(f"{target} is inside the public tool ({root}); the workspace must live elsewhere, e.g. ~/writing")


def template_files(template: Path) -> list[Path]:
    return sorted(p.relative_to(template) for p in template.rglob("*") if p.is_file())


def blocking_paths(target: Path, files: list[Path]) -> list[Path]:
    blocked = set()
    for rel in files:
        path = target / rel
        for folder in (target, *reversed(list(path.parents)[: len(rel.parts) - 1])):
            if folder.exists() and not folder.is_dir():
                blocked.add(folder)
        if path.is_dir():
            blocked.add(path)
    return sorted(blocked)


def is_redundant_gitkeep(rel: Path, dst: Path) -> bool:
    return rel.name == ".gitkeep" and dst.parent.is_dir() and any(dst.parent.iterdir())


def run_git(git: str, target: Path, *args: str) -> None:
    result = subprocess.run([git, *args], cwd=target, capture_output=True, text=True)
    if result.returncode != 0:
        raise InputError(f"git {args[0]} failed in {target}: {result.stderr.strip() or result.returncode}")


def git_init(target: Path, git: str) -> None:
    if not (target / ".git").exists():
        run_git(git, target, "init", "-q", "-b", "main")


def commit_added(target: Path, git: str, added: list[Path]) -> None:
    if added:
        paths = [rel.as_posix() for rel in added]
        run_git(git, target, "add", "--", *paths)
        run_git(git, target, "commit", "-q", "-m", "setup: add workspace files", "--", *paths)


def init_workspace(target: Path, skill_dir: Path = SKILL_DIR) -> tuple[list[Path], list[Path]]:
    target = target.expanduser().resolve()
    refuse_inside_tool(target, skill_dir)
    git = shutil.which("git")
    if git is None:
        raise InputError("git is not installed; the workspace needs it to keep its history")
    template = skill_dir / "assets" / "workspace"
    files = template_files(template)
    blocked = blocking_paths(target, files)
    if blocked:
        raise InputError("these paths are in the way and are not folders: " + ", ".join(str(p) for p in blocked))
    added: list[Path] = []
    skipped: list[Path] = []
    for rel in files:
        dst = target / rel
        if dst.exists():
            skipped.append(rel)
        elif not is_redundant_gitkeep(rel, dst):
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(template / rel, dst)
            added.append(rel)
    git_init(target, git)
    commit_added(target, git, added)
    return added, skipped


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Create or complete a private writing-coach workspace. Never overwrites a file.")
    ap.add_argument("dir", nargs="?", default="~/writing", help="workspace folder (default ~/writing)")
    args = ap.parse_args(argv)
    utf8_stdout()
    target = Path(args.dir).expanduser()
    try:
        added, skipped = init_workspace(target)
    except (InputError, OSError) as e:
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
