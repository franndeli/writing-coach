# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project uses [Semantic Versioning](https://semver.org/).

## [0.2.0] - 2026-12-11

The tool now does one thing: you tell it something, and it gives you back a post. This release breaks existing
setups; read what was removed.

### Changed
- **Two commands: `write` and `setup`.** `write` takes what you want to tell, dictated or pasted in any language,
  and the platforms (LinkedIn, X, blog; default LinkedIn and X). It returns a clean post for each, in the language
  of your samples for that platform, faithful to what you said: your sentences reordered and cut, or a plain
  translation in your voice. `setup` creates the private workspace and builds `STYLE.md` from your samples.
- **The coach may now add words.** Under each post it lists what it added ("nothing" when so) and the facts it is
  missing, as questions. It still never invents an event, a result, a number or a name, and writes the post
  without them. The list is the coach's judgement; no script checks it.
- **`save.py`** saves the raw text byte for byte and refuses to replace it, appends your later answers verbatim,
  and saves samples without ever replacing one.
- **`check_x_length.py`** fails when an X post, or any post of a thread, is over 280 characters. That is the only
  check on a post: no script catches an invented fact, number or name; that rests on the coach and on the
  "Added by me" list.
- **Publishing language** is set once in the workspace `AGENTS.md`; the coach asks the first time.
- Setup refuses to create a workspace inside the tool, fails when git is missing or a git step fails, checks that
  nothing is in the way before writing a file, and commits exactly the files it created. Each workflow commits only
  the files it wrote.
- When you approve a post, it joins your samples and the coach refreshes `STYLE.md`, telling you in one line what
  changed. X is a supported platform (`samples/x/`).

### Removed
- `check_words.py`, `glue_words.txt` and the rule that the coach never adds words of its own.
- The journal and everything built on it: capture, tags, themes, candidates, monthly rollups, the journal review,
  promote, and `journal.py`.
- `GOALS.md` and the goals interview.
- `doctor` and `doctor.py`. Setup still creates a local git repository and never adds a remote.
- The commands `coach-init`, `doctor`, `goals`, `journal`, `review-journal`, `promote`, `bootstrap-style`,
  `new-draft`, `interview`, `restructure`, `challenge`, `check`, `learn`, `update-style` and `publish`.
- The feedback log, `feedback/preferences.md` and the "3 consistent decisions" rule for style changes.
- Draft files `brief.md`, `interview.md`, `allow.txt`, `structure-*.md` and `final-*.md`, and the `templates/` folder.

There is no migration. In a workspace created by 0.1.1, the coach ignores `journal/`, `GOALS.md`, `feedback/`
and `templates/`; delete them if you no longer want them. That workspace's `AGENTS.md` still says the coach never
adds words, and personal overrides win: delete that line to get the new behaviour.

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
