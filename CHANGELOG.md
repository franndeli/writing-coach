# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses [Semantic Versioning](https://semver.org/).

## [0.2.0] - 2026-12-11

The tool now does one thing: you give it what you want to tell, and it gives you back a post. This release breaks
existing setups; read what was removed.

### Changed
- **Two commands: `write` and `setup`.** `write` takes your raw material and the platforms (LinkedIn, X, blog;
  default LinkedIn and X), saves the raw text untouched, and returns a post for each platform built from your own
  sentences. `setup` creates the private workspace and builds `STYLE.md` from your samples.
- **The coach now fills gaps in your voice**, following `STYLE.md`, instead of only asking. Every word it adds is
  marked `{+like this+}`, and `check_words.py` lists them. It still never invents an event, a result, a number or a
  name: it leaves an `[ASK: …]` and asks.
- `check_words.py` takes one argument, the post. Connecting words (`and`, `but`, `so`…) the coach adds are no longer
  exempt; they are marked like any other added word. An added number fails the check.
- When you approve a post, it goes into `samples/` and the coach refreshes `STYLE.md` itself, telling you in one
  line what changed. Git history is the record.
- X is a supported platform (`samples/x/`).

### Removed
- The journal and everything built on it: capture, tags, themes, candidates, monthly rollups, the journal review,
  promote, and `journal.py`.
- `GOALS.md` and the goals interview.
- `doctor` and `doctor.py`. Setup still creates a local git repository and never adds a remote.
- The commands `coach-init`, `doctor`, `goals`, `journal`, `review-journal`, `promote`, `bootstrap-style`,
  `new-draft`, `interview`, `restructure`, `challenge`, `check`, `learn`, `update-style` and `publish`.
- The feedback log, `feedback/preferences.md` and the "3 consistent decisions" rule for style changes.
- Draft files `brief.md`, `interview.md`, `allow.txt` and `structure-*.md`, the `templates/` folder, and the
  `check_words.py` options `--draft`, `--source`, `--sources-only`, `--section`, `--glue` and `--min-run`.
- The rule that the coach never adds words of its own. It is replaced by: every added word is marked and listed.

There is no migration. In a workspace created by 0.1.1, the coach ignores `journal/`, `GOALS.md`, `feedback/`
and `templates/`; delete them if you no longer want them. That workspace's `AGENTS.md` still says the coach never
adds words, and personal overrides win: delete that line to get gap filling.

## [0.1.1] - 2026-10-31

### Changed
- README: npm and Pi package badges; Pi install now uses `pi install npm:writing-coach`.
- The npm package excludes Python cache files and runs the test suite before publishing.

## [0.1.0] - 2026-10-31

First public release.

### Added
- **The writing-coach skill**, a portable [Agent Skill](https://agentskills.io) that restructures a writer's own words into
  LinkedIn posts and blog articles. It never adds words of its own; missing material becomes `[GAP: question]`s.
- **`check_words.py`**: verifies mechanically that a text uses only the writer's words (verbatim runs, whole clauses,
  a glue-word whitelist, `allow.txt`, `--section`, `--sources-only`).
- **Journal**: verbatim, append-only capture of voice dictations (`journal.py`), theme tagging, quietly noted
  candidates, monthly digests, and a critical **review** that rules ideas IN or OUT against `GOALS.md`.
- **Writing workflows**: bootstrap STYLE.md from samples, goals interview, new draft, interview, restructure,
  challenge, check, learn (feedback scoped `post` vs `preference`), update style, publish.
- **Private workspace**: `init_workspace.py` creates one (default `~/writing`) and never overwrites existing files.
- **`doctor.py`**: workspace health and privacy check. It fails if a git remote is a public GitHub repository.
- **Install paths**: `npx skills add` (Claude Code, Codex, Cursor and more), a Claude Code plugin and marketplace with
  15 slash commands, and a Pi package with the same commands.
- **Worked example** of a fictional writer covering the whole loop, kept honest by tests.
- Windows, macOS and Linux support, tested on Python 3.9 and 3.13.

[0.2.0]: https://github.com/franndeli/writing-coach/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/franndeli/writing-coach/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/franndeli/writing-coach/releases/tag/v0.1.0
