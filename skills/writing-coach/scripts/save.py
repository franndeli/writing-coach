#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from inputs import InputError, read_input, utf8_stdout

MARKER = ".writing-coach"
PLATFORMS = ("linkedin", "x", "blog")
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def find_workspace(start: Path) -> Path:
    for folder in (start, *start.parents):
        if (folder / MARKER).is_file():
            return folder
    raise InputError(f"no {MARKER} marker in {start} or its parents: run this from the workspace")


def checked_name(name: str) -> str:
    if not NAME_RE.match(name):
        raise InputError(f"{name!r} must be lowercase words joined by hyphens, e.g. meetings-tax")
    return name


def draft_dir(workspace: Path, slug: str) -> Path:
    return workspace / "drafts" / checked_name(slug)


def save_raw(workspace: Path, slug: str, source: Path) -> Path:
    data = read_input(source)
    folder = draft_dir(workspace, slug)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "raw.md"
    try:
        with target.open("xb") as f:
            f.write(data)
    except FileExistsError:
        raise InputError(f"{target} already exists and is never replaced: pick another slug") from None
    return target


def save_answer(workspace: Path, slug: str, source: Path) -> Path:
    data = read_input(source)
    folder = draft_dir(workspace, slug)
    if not (folder / "raw.md").is_file():
        raise InputError(f"no raw.md in {folder}: save the raw text first")
    target = folder / "answers.md"
    previous = target.read_bytes() if target.exists() else b""
    separator = b"" if not previous else b"\n" if previous.endswith(b"\n") else b"\n\n"
    with target.open("ab") as f:
        f.write(separator + data)
    return target


def free_sample_path(folder: Path, name: str, data: bytes) -> Path | None:
    for n in range(1, 1000):
        candidate = folder / (f"{name}.md" if n == 1 else f"{name}-{n}.md")
        if not candidate.exists():
            return candidate
        if candidate.is_file() and candidate.read_bytes() == data:
            return None
    raise InputError(f"too many samples named {name} in {folder}")


def save_sample(workspace: Path, platform: str, name: str, source: Path) -> Path | None:
    if platform not in PLATFORMS:
        raise InputError(f"platform must be one of {', '.join(PLATFORMS)}")
    data = read_input(source)
    folder = workspace / "samples" / platform
    folder.mkdir(parents=True, exist_ok=True)
    target = free_sample_path(folder, checked_name(name), data)
    if target is not None:
        with target.open("xb") as f:
            f.write(data)
    return target


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Save the writer's text into the workspace. Never replaces a file.")
    sub = ap.add_subparsers(dest="kind", required=True)
    raw = sub.add_parser("raw", help="create drafts/<slug>/raw.md from FILE; refuses if it exists")
    raw.add_argument("slug")
    raw.add_argument("file", type=Path)
    answer = sub.add_parser("answer", help="append FILE verbatim to drafts/<slug>/answers.md")
    answer.add_argument("slug")
    answer.add_argument("file", type=Path)
    sample = sub.add_parser("sample", help="create samples/<platform>/<name>.md; an identical one is kept, a different one gets a new name")
    sample.add_argument("platform")
    sample.add_argument("name")
    sample.add_argument("file", type=Path)
    args = ap.parse_args(argv)
    utf8_stdout()
    try:
        workspace = find_workspace(Path.cwd().resolve())
        if args.kind == "raw":
            print(f"saved {save_raw(workspace, args.slug, args.file)}")
        elif args.kind == "answer":
            print(f"appended to {save_answer(workspace, args.slug, args.file)}")
        else:
            target = save_sample(workspace, args.platform, args.name, args.file)
            print("identical sample already saved" if target is None else f"saved {target}")
    except (InputError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
