#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

from inputs import InputError, read_input_text, utf8_stdout

X_LIMIT = 280
NUMBER_RE = re.compile(r"\d+(?:[.,'\u00a0\u202f]\d+)*")
THREAD_SEPARATOR_RE = re.compile(r"(?m)^---[ \t]*$")
POST_NAME_RE = re.compile(r"^post-([a-z]+)\.md$")


def numbers(text: str) -> list[str]:
    return [re.sub(r"\D", "", token) for token in NUMBER_RE.findall(text)]


def thread_parts(post: str) -> list[str]:
    return [part.strip() for part in THREAD_SEPARATOR_RE.split(post) if part.strip()]


@dataclass
class Problems:
    new_numbers: list[str]
    long_parts: list[tuple[int, int]]

    @property
    def ok(self) -> bool:
        return not (self.new_numbers or self.long_parts)


def check(post: str, platform: str, writer_text: str) -> Problems:
    known = set(numbers(writer_text))
    new = [n for n in dict.fromkeys(numbers(post)) if n not in known]
    long_parts = [(i, len(part)) for i, part in enumerate(thread_parts(post), 1) if len(part) > X_LIMIT] if platform == "x" else []
    return Problems(new, long_parts)


def platform_of(post: Path) -> str:
    m = POST_NAME_RE.match(post.name)
    if not m:
        raise InputError(f"{post.name} must be named post-<platform>.md")
    return m.group(1)


def writer_text(draft: Path) -> str:
    answers = draft / "answers.md"
    return read_input_text(draft / "raw.md") + ("\n" + read_input_text(answers) if answers.exists() else "")


def report(post: Path, problems: Problems) -> None:
    for n in problems.new_numbers:
        print(f"✗ {n}: this number is not in the raw text or the answers. Ask the writer.")
    for i, length in problems.long_parts:
        print(f"✗ post {i} of the thread has {length} characters; X allows {X_LIMIT}.")
    if problems.ok:
        print(f"✅ {post}: every number comes from the writer and the length fits.")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Check a post: numbers in digits must come from the writer, X posts must fit 280 characters.")
    ap.add_argument("post", type=Path, help="e.g. drafts/<slug>/post-x.md")
    args = ap.parse_args(argv)
    utf8_stdout()
    try:
        problems = check(read_input_text(args.post), platform_of(args.post), writer_text(args.post.parent))
    except (InputError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    report(args.post, problems)
    return 0 if problems.ok else 1


if __name__ == "__main__":
    sys.exit(main())
