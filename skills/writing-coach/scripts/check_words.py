#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

GLUE_FILE = Path(__file__).resolve().parent / "glue_words.txt"
WRITER_FILES = ("raw.md", "answers.md")
MIN_RUN = 3

WORD_RE = re.compile(r"[^\W_]+(?:'[^\W_]+)*", re.UNICODE)
CLAUSE_SPLIT_RE = re.compile(r"[.!?;:,()\[\]\"“”«»—–…\n]+")
ADDED_RE = re.compile(r"\{\+(.*?)\+\}")
ASK_RE = re.compile(r"\[ASK\b[^\]]*\]", re.IGNORECASE)
DIGIT_RE = re.compile(r"\d")


def load_glue(path: Path = GLUE_FILE) -> set[str]:
    lines = (line.strip().lower() for line in path.read_text(encoding="utf-8-sig").splitlines())
    return {line for line in lines if line and not line.startswith("#")}


def normalize(text: str) -> str:
    return text.replace("’", "'").replace("‘", "'").replace("`", "'").lower()


def strip_markdown(text: str) -> str:
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.DOTALL)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"https?://\S+", "", text)
    text = re.sub(r"(?m)^\s*(?:[-*+]|\d+[.)])\s+", "\n", text)
    text = re.sub(r"(?m)^\s*#{1,6}\s*", "\n", text)
    return re.sub(r"[*_~]+", " ", text)


def words(text: str) -> list[str]:
    return WORD_RE.findall(normalize(text))


def clauses(text: str) -> list[list[str]]:
    chunks = (WORD_RE.findall(chunk) for chunk in CLAUSE_SPLIT_RE.split(normalize(text)))
    return [chunk for chunk in chunks if chunk]


def writer_texts(draft_dir: Path) -> list[str]:
    paths = (draft_dir / name for name in WRITER_FILES)
    return [strip_markdown(p.read_text(encoding="utf-8-sig")) for p in paths if p.exists()]


@dataclass
class Source:
    stream: str
    clause_cores: set[tuple[str, ...]]

    def contains(self, seq: list[str]) -> bool:
        return (" " + " ".join(seq) + " ") in self.stream


def _core(seq: list[str], glue: set[str]) -> list[str]:
    i, j = 0, len(seq)
    while i < j and seq[i] in glue:
        i += 1
    while j > i and seq[j - 1] in glue:
        j -= 1
    return seq[i:j]


def build_source(texts: list[str], glue: set[str]) -> Source:
    paragraphs = [" ".join(words(p)) for t in texts for p in re.split(r"\n\s*\n", t)]
    cores = {tuple(_core(c, glue)) for t in texts for c in clauses(t)}
    cores.discard(())
    return Source(stream=" " + " ¶ ".join(p for p in paragraphs if p) + " ", clause_cores=cores)


def covered_words(clause: list[str], src: Source, glue: set[str]) -> list[bool]:
    covered = [False] * len(clause)
    for i in range(len(clause)):
        for j in range(i + 1, len(clause) + 1):
            span = clause[i:j]
            if not src.contains(span):
                break
            non_glue = sum(1 for w in span if w not in glue)
            core = tuple(_core(span, glue))
            if len(span) >= MIN_RUN or non_glue >= 2 or (core and core in src.clause_cores):
                for k in range(i, j):
                    covered[k] = True
    return covered


def unmarked_spans(line: str, src: Source, glue: set[str]) -> list[str]:
    spans: list[str] = []
    for clause in clauses(strip_markdown(line)):
        run: list[str] = []
        for word, ok in zip(clause, covered_words(clause, src, glue)):
            if ok and run:
                spans.append(" ".join(run))
                run = []
            elif not ok:
                run.append(word)
        if run:
            spans.append(" ".join(run))
    return spans


@dataclass
class Report:
    added: list[tuple[int, str]] = field(default_factory=list)
    numbers: list[tuple[int, str]] = field(default_factory=list)
    questions: list[tuple[int, str]] = field(default_factory=list)
    unmarked: list[tuple[int, str]] = field(default_factory=list)

    @property
    def ready(self) -> bool:
        return not (self.numbers or self.questions or self.unmarked)


def blank_preserving_lines(pattern: str, text: str) -> str:
    return re.sub(pattern, lambda m: "\n" * m.group(0).count("\n"), text, flags=re.DOTALL)


def check_post(text: str, src: Source, glue: set[str]) -> Report:
    report = Report()
    body = blank_preserving_lines(r"\A---\n.*?\n---\n", text)
    body = blank_preserving_lines(r"<!--.*?-->", body)
    for line_no, line in enumerate(body.splitlines(), start=1):
        for added in ADDED_RE.findall(line):
            report.added.append((line_no, added.strip()))
            if DIGIT_RE.search(added):
                report.numbers.append((line_no, added.strip()))
        report.questions += [(line_no, ask) for ask in ASK_RE.findall(line)]
        writer_line = ASK_RE.sub(" ", ADDED_RE.sub(" ", line))
        report.unmarked += [(line_no, span) for span in unmarked_spans(writer_line, src, glue)]
    return report


def print_section(title: str, items: list[tuple[int, str]]) -> None:
    if not items:
        return
    print(f"\n{title} ({len(items)}):")
    for line_no, text in items:
        print(f"  line {line_no}: {text}")


def print_report(post: Path, report: Report) -> None:
    print(post)
    print_section("Added by the coach", report.added)
    print_section("Numbers the coach added (not allowed, ask the writer)", report.numbers)
    print_section("Open questions for the writer", report.questions)
    print_section("Not marked and not the writer's (mark them or remove them)", report.unmarked)
    print("\n✅ Ready for review: every unmarked word is the writer's." if report.ready else "\n⚠️  Not ready.")


def _utf8_stdout() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="List every word in a post that is not the writer's.")
    ap.add_argument("post", type=Path, help="post to check, e.g. drafts/<slug>/post-linkedin.md")
    args = ap.parse_args(argv)
    _utf8_stdout()
    draft_dir = args.post.parent
    if not args.post.exists():
        print(f"error: {args.post} not found", file=sys.stderr)
        return 2
    if not (draft_dir / "raw.md").exists():
        print(f"error: no raw.md in {draft_dir}", file=sys.stderr)
        return 2
    glue = load_glue()
    report = check_post(args.post.read_text(encoding="utf-8-sig"), build_source(writer_texts(draft_dir), glue), glue)
    print_report(args.post, report)
    return 0 if report.ready else 1


if __name__ == "__main__":
    sys.exit(main())
