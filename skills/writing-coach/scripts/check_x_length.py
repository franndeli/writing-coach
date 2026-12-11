#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from inputs import InputError, read_input_text, utf8_stdout

X_LIMIT = 280
THREAD_SEPARATOR_RE = re.compile(r"(?m)^---[ \t]*$")


def thread_parts(post: str) -> list[str]:
    return [part.strip() for part in THREAD_SEPARATOR_RE.split(post) if part.strip()]


def too_long(post: str) -> list[tuple[int, int]]:
    return [(i, len(part)) for i, part in enumerate(thread_parts(post), 1) if len(part) > X_LIMIT]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=f"Fail when an X post, or any post of a thread split by '---' lines, is over {X_LIMIT} characters.")
    ap.add_argument("post", type=Path, help="e.g. drafts/<slug>/post-x.md")
    args = ap.parse_args(argv)
    utf8_stdout()
    try:
        long_parts = too_long(read_input_text(args.post))
    except (InputError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    for i, length in long_parts:
        print(f"✗ post {i} has {length} characters; X allows {X_LIMIT}.")
    if not long_parts:
        print(f"✅ {args.post}: every post fits in {X_LIMIT} characters.")
    return 1 if long_parts else 0


if __name__ == "__main__":
    sys.exit(main())
